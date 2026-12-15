from types import SimpleNamespace

from scripts import export_web


class FakeCursor:
    def __init__(self, results):
        self.results = iter(results)
        self.current = []

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def execute(self, *_args, **_kwargs):
        self.current = next(self.results)

    def fetchall(self):
        return self.current


class FakeConnection:
    def __init__(self, results):
        self.results = results

    def get_cursor(self, factory=None):
        return FakeCursor(self.results)


def test_export_groups_events_and_news_by_interest_group(tmp_path, monkeypatch):
    igs = [
        SimpleNamespace(id="ai", name="AI", description="AI desc"),
        SimpleNamespace(id="web", name="Web Development", description="Web desc"),
    ]
    monkeypatch.setattr(export_web.registry, "all_active", lambda: igs)
    monkeypatch.setattr(
        export_web,
        "db_conn",
        FakeConnection(
            [
                [
                    {"id": 1, "title": "Both", "summary": "<b>Both</b> &amp; more", "ig": "AI", "category": "Hackathons", "apply_link": "u1"},
                    {"id": 2, "title": "A story", "ig": "Web Development", "category": "News", "apply_link": "u2"},
                    {"id": 3, "title": "Old", "ig": "AI", "category": "Hackathons", "apply_link": "u3", "deadline": "2020-01-01T00:00:00+05:30"},
                    {"id": 4, "title": "Legacy story", "ig": "Data Science", "category": "News", "apply_link": "u4"},
                    {"id": 5, "title": "Legacy story", "ig": "AI", "category": "News", "apply_link": "u4"},
                    {"id": 6, "title": "Ancient", "ig": "AI", "category": "News", "apply_link": "u6"},
                ],
                [
                    {"event_id": 1, "ig_name": "AI"},
                    {"event_id": 1, "ig_name": "Web Development"},
                    {"event_id": 2, "ig_name": "Web Development"},
                    {"event_id": 3, "ig_name": "AI"},
                ],
                [
                    {"url": "u2", "source": "Example"},
                    {"url": "u6", "source": "Example", "published_at": "1577836800"},
                ],
            ]
        ),
    )

    payload = export_web.export(tmp_path / "data.json")

    groups = {g["name"]: g for g in payload["interest_groups"]}
    assert [e["title"] for e in groups["AI"]["events"]] == ["Both"]
    assert groups["AI"]["events"][0]["summary"] == "Both & more"
    assert [e["title"] for e in groups["Web Development"]["events"]] == ["Both"]
    assert [n["source"] for n in groups["Web Development"]["news"]] == ["Example"]
    # Legacy merged IG names fold into the surviving group, without duplication.
    assert [n["title"] for n in groups["AI"]["news"]] == ["Legacy story"]
    assert "Ancient" not in [n["title"] for n in groups["AI"]["news"]]
    assert (tmp_path / "data.json").exists()


def test_summary_drops_link_roundup_noise():
    noisy = (
        "Article URL: https://example.com/post Comments URL: "
        "https://news.ycombinator.com/item?id=1 Points: 212 # Comments: 88"
    )
    assert export_web._summary(noisy) is None
    assert (
        export_web._summary(f"A useful release. {noisy}")
        == "A useful release."
    )
    assert (
        export_web._summary("Big news today. Continue reading on UX Planet ›")
        == "Big news today."
    )
    assert (
        export_web._summary("Short take. The post Thing appeared first on Site .")
        == "Short take."
    )
