"""Export the latest interest-group results to web/data.json for the static UI."""

from __future__ import annotations

import argparse
import html
import json
import re
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from psycopg2.extras import RealDictCursor

from src.config.interest_groups import registry
from src.db.connection import db_conn


TAG_RE = re.compile(r"<[^>]+>")
ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}")
HN_NOISE_RE = re.compile(
    r"(?:Article URL|Comments URL|Points|#\s*Comments)\s*:.*?"
    r"(?=(?:Article URL|Comments URL|Points|#\s*Comments)\s*:|$)",
    re.IGNORECASE,
)
FEED_TAIL_RE = re.compile(
    r"\s*(?:Continue reading.*|The post .*? appeared first on .*?|Read more.*)$",
    re.IGNORECASE,
)
NEWS_MAX_AGE_DAYS = 30


def _json_value(value):
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    return value


def _text(value):
    """Strip scraped HTML and entities so cards show readable text."""
    if not value:
        return None
    text = html.unescape(TAG_RE.sub(" ", str(value)))
    return re.sub(r"\s+", " ", text).strip() or None


def _summary(value):
    """Drop link-roundup metadata that sometimes leaks into a generated summary."""
    text = _text(value)
    if not text:
        return None
    cleaned = re.sub(r"\s+", " ", HN_NOISE_RE.sub(" ", text)).strip(" ·|—")
    cleaned = FEED_TAIL_RE.sub("", cleaned).strip(" ·|—»›-")
    return cleaned or None


def _deadline_and_days_left(row: dict) -> tuple[str | None, int | None]:
    """Recompute days left at export time so old rows never look upcoming."""
    raw = _text(row.get("deadline"))
    if raw:
        match = ISO_DATE_RE.match(raw)
        if match:
            deadline = date.fromisoformat(raw[:10])
            return deadline.isoformat(), (deadline - date.today()).days
    stored = row.get("days_left")
    created = row.get("created_at")
    if created and stored is not None:
        deadline = (created + timedelta(days=int(stored))).date()
        return (raw or deadline.isoformat()), (deadline - date.today()).days
    return raw, (int(stored) if stored is not None else None)


def _published_at(row: dict, epoch) -> str:
    """Prefer the article's real publish time over our scrape time."""
    if epoch:
        try:
            return datetime.fromtimestamp(int(epoch), tz=timezone.utc).isoformat()
        except (TypeError, ValueError, OSError):
            pass
    return _json_value(row.get("created_at"))


def _older_than(iso: str | None, max_days: int) -> bool:
    """True when an ISO timestamp is older than max_days (unknown => keep)."""
    if not iso:
        return False
    try:
        when = datetime.fromisoformat(str(iso))
    except ValueError:
        return False
    if when.tzinfo is None:
        when = when.replace(tzinfo=timezone.utc)
    return when < datetime.now(timezone.utc) - timedelta(days=max_days)


def _clean_event(row: dict, source: str | None, epoch=None) -> dict:
    deadline, days_left = _deadline_and_days_left(row)
    return {
        "title": _text(row.get("title")),
        "summary": _summary(row.get("summary")),
        "url": row.get("apply_link"),
        "category": _text(row.get("category")),
        "platform": _text(row.get("platform")),
        "location": _text(row.get("location")),
        "deadline": deadline,
        "days_left": days_left,
        "score": row.get("validity_score"),
        "source": source,
        "published_at": _published_at(row, epoch),
    }


def export(output: Path) -> dict:
    with db_conn.get_cursor(factory=RealDictCursor) as cur:
        cur.execute(
            """
            SELECT id, title, ig, category, summary, apply_link, validity_score,
                   platform, location, days_left, deadline, created_at
            FROM events
            ORDER BY validity_score DESC NULLS LAST, created_at DESC
            """
        )
        events = cur.fetchall()

        cur.execute("SELECT event_id, ig_name FROM event_interest_groups")
        memberships: dict[int, set[str]] = {}
        for row in cur.fetchall():
            memberships.setdefault(row["event_id"], set()).add(row["ig_name"])

        cur.execute(
            "SELECT url, source, data->>'published_at' AS published_at "
            "FROM scraped_data WHERE source IS NOT NULL OR data ? 'published_at'"
        )
        sources: dict[str, str] = {}
        published: dict[str, str] = {}
        for row in cur.fetchall():
            if row["source"]:
                sources.setdefault(row["url"], row["source"])
            if row.get("published_at"):
                published.setdefault(row["url"], row["published_at"])

    by_ig: dict[str, dict[str, list[dict]]] = {
        ig.name: {"events": [], "news": []} for ig in registry.all_active()
    }
    lookup = {ig.name.lower(): ig.name for ig in registry.all_active()}
    seen_items: set[tuple[str, str, str]] = set()

    for row in events:
        ig_names = set(memberships.get(row["id"], set()))
        if row.get("ig"):
            ig_names.add(row["ig"])
        url = row.get("apply_link")
        item = _clean_event(row, sources.get(url), published.get(url))
        bucket = "news" if str(row.get("category", "")).lower() == "news" else "events"
        if item["days_left"] is not None and item["days_left"] < 0:
            continue
        created = row.get("created_at")
        if (
            item["days_left"] is None
            and isinstance(created, datetime)
            and created < datetime.now(timezone.utc) - timedelta(days=30)
        ):
            continue
        if bucket == "news" and _older_than(item["published_at"], NEWS_MAX_AGE_DAYS):
            continue
        for raw_name in ig_names:
            # Legacy rows may still carry merged IG names (e.g. "Data Science").
            name = registry.normalize(raw_name) or lookup.get(
                str(raw_name).strip().lower()
            )
            if not name:
                continue
            key = (name, bucket, url or item["title"])
            if key in seen_items:
                continue  # same article attributed to a merged/legacy IG
            seen_items.add(key)
            by_ig[name][bucket].append(item)

    groups = []
    for ig in registry.all_active():
        events_for_ig = sorted(
            by_ig[ig.name]["events"],
            key=lambda e: (e["days_left"] is None, e["days_left"] or 0),
        )
        groups.append(
            {
                "id": ig.id,
                "name": ig.name,
                "description": ig.description,
                "events": events_for_ig[:12],
                "news": sorted(
                    by_ig[ig.name]["news"],
                    # Highest-scored stories first so major releases survive the cap.
                    key=lambda n: (n["score"] or 0, n["published_at"] or ""),
                    reverse=True,
                )[:12],
            }
        )

    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "interest_groups": groups,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return payload


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("web/data.json"))
    args = parser.parse_args()
    payload = export(args.output)
    total = sum(
        len(g["events"]) + len(g["news"]) for g in payload["interest_groups"]
    )
    print(f"Exported {total} items across {len(payload['interest_groups'])} interest groups to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
