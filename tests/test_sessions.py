import json
import os
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from rp_why_baseline import RPWhyAnalyzer
from rp_why_sessions import (
    SESSIONS_DBS_ENV,
    connect_sessions,
    default_sessions_db,
    describe_sources,
    sessions_db_paths,
)


def goose_database(path, session_id, prompt, extra_column=True):
    extra = ", accumulated_total_tokens INTEGER" if extra_column else ""
    with sqlite3.connect(path) as connection:
        connection.executescript(
            f"""
            CREATE TABLE sessions (
                id TEXT PRIMARY KEY, name TEXT NOT NULL DEFAULT '', session_type TEXT NOT NULL,
                working_dir TEXT NOT NULL, created_at TIMESTAMP, updated_at TIMESTAMP{extra}
            );
            CREATE TABLE messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT, session_id TEXT NOT NULL, role TEXT NOT NULL,
                content_json TEXT NOT NULL, created_timestamp INTEGER NOT NULL
            );
            """
        )
        connection.execute(
            "INSERT INTO sessions(id, session_type, working_dir, created_at, updated_at) "
            "VALUES (?, 'user', '/work', '2026-12-15 10:00:00', '2026-12-15 10:05:00')",
            (session_id,),
        )
        connection.execute(
            "INSERT INTO messages(session_id, role, content_json, created_timestamp) "
            "VALUES (?, 'user', ?, 1797328800)",
            (session_id, json.dumps([{"type": "text", "text": prompt}])),
        )


class SessionSourceTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.folder = Path(self.temporary.name)
        self.first = self.folder / "first.db"
        self.second = self.folder / "second.db"
        goose_database(self.first, "20261215_1", "design the index")
        goose_database(self.second, "20261215_1", "review the gateway", extra_column=False)

    def tearDown(self):
        self.temporary.cleanup()

    def test_defaults_to_the_goose_sessions_database(self):
        with patch.dict(os.environ, {SESSIONS_DBS_ENV: ""}):
            self.assertEqual(sessions_db_paths(), [default_sessions_db()])

    def test_reads_a_path_list_from_the_environment(self):
        value = os.pathsep.join([str(self.first), str(self.second)])
        with patch.dict(os.environ, {SESSIONS_DBS_ENV: value}):
            self.assertEqual(sessions_db_paths(), [self.first, self.second])
            self.assertEqual(describe_sources(), f"2 session databases from ${SESSIONS_DBS_ENV}")

    def test_one_database_is_opened_directly(self):
        connection = connect_sessions([self.first])
        self.assertEqual(connection.execute("SELECT id FROM sessions").fetchall(), [("20261215_1",)])
        connection.close()

    def test_several_databases_merge_without_id_collisions(self):
        connection = connect_sessions([self.first, self.folder / "missing.db", self.second])
        sessions = connection.execute(
            "SELECT id, accumulated_total_tokens FROM sessions ORDER BY id"
        ).fetchall()
        self.assertEqual(sessions, [("1:20261215_1", None), ("20261215_1", None)])
        joined = connection.execute(
            "SELECT s.id, json_extract(m.content_json, '$[0].text') FROM sessions s "
            "JOIN messages m ON m.session_id = s.id ORDER BY s.id"
        ).fetchall()
        self.assertEqual(
            joined, [("1:20261215_1", "review the gateway"), ("20261215_1", "design the index")]
        )
        ids = [row[0] for row in connection.execute("SELECT id FROM messages")]
        self.assertEqual(len(ids), len(set(ids)))
        connection.close()

    def test_sources_are_not_changed(self):
        before = [path.read_bytes() for path in (self.first, self.second)]
        connect_sessions([self.first, self.second]).close()
        self.assertEqual(before, [path.read_bytes() for path in (self.first, self.second)])

    def test_missing_sources_return_none(self):
        self.assertIsNone(connect_sessions([self.folder / "missing.db"]))

    def test_the_analyzer_reads_every_configured_database(self):
        value = os.pathsep.join([str(self.first), str(self.second)])
        with patch.dict(os.environ, {SESSIONS_DBS_ENV: value}):
            analyzer = RPWhyAnalyzer()
            self.assertTrue(analyzer.connect())
            try:
                self.assertEqual(analyzer.get_data_summary()["sessions"], 2)
            finally:
                analyzer.close()


if __name__ == "__main__":
    unittest.main()
