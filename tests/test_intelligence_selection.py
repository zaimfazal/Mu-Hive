"""Selection logic for the daily Intelligence cap.

The cap is shared by two tracks: dated articles (newest publication first,
release sources pulled forward) and undated discovery pages (reserved
quarter). A single global ORDER BY starved one track or the other.
"""

import unittest
from unittest.mock import patch

from src.db.connection import db_conn
from src.db.postgres_database import DatabaseFacade


class RecordingCursor:
    def __init__(self):
        self.sql = ""
        self.params = ()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def execute(self, sql, params=None):
        self.sql = " ".join(sql.split())
        self.params = tuple(params or ())

    def fetchall(self):
        return []

    def fetchone(self):
        return None


class TestIntelligenceSelection(unittest.TestCase):
    def _select(self, limit):
        cursor = RecordingCursor()
        with patch.object(db_conn, "get_cursor", return_value=cursor):
            rows = DatabaseFacade().get_unprocessed_for_intelligence(limit=limit)
        return rows, cursor

    def test_splits_cap_between_dated_and_undated_tracks(self):
        rows, cursor = self._select(40)

        self.assertEqual(rows, [])
        self.assertIn("UNION ALL", cursor.sql)
        self.assertIn("published_at", cursor.sql)
        self.assertIn("url ~*", cursor.sql)
        # Per-IG ranking keeps one high-volume group from eating the cap.
        self.assertIn("PARTITION BY d.ig", cursor.sql)

        # Dated track keeps the bulk of the cap; discovery gets the rest.
        self.assertIn(30, cursor.params)
        self.assertIn(10, cursor.params)


if __name__ == "__main__":
    unittest.main()
