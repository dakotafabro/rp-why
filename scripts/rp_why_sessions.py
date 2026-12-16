from __future__ import annotations

import os
import platform
import sqlite3
from pathlib import Path

SESSIONS_DBS_ENV = "RPWHY_SESSIONS_DBS"
MERGED_TABLES = ("sessions", "messages")
MESSAGE_ID_OFFSET = 10**12


def default_sessions_db() -> Path:
    if platform.system() == "Windows":
        return Path(os.environ.get("LOCALAPPDATA", "")) / "goose" / "sessions" / "sessions.db"
    return Path.home() / ".local/share/goose/sessions/sessions.db"


def sessions_db_paths() -> list[Path]:
    configured = os.environ.get(SESSIONS_DBS_ENV, "")
    paths = [Path(part).expanduser() for part in configured.split(os.pathsep) if part.strip()]
    return paths or [default_sessions_db()]


def describe_sources(paths: list[Path] | None = None) -> str:
    chosen = paths if paths is not None else sessions_db_paths()
    if len(chosen) == 1:
        return str(chosen[0])
    return f"{len(chosen)} session databases from ${SESSIONS_DBS_ENV}"


def connect_sessions(paths: list[Path] | None = None) -> sqlite3.Connection | None:
    existing = [path for path in (paths if paths is not None else sessions_db_paths()) if path.is_file()]
    if not existing:
        return None
    if len(existing) == 1:
        return sqlite3.connect(str(existing[0]))
    merged = sqlite3.connect("file::memory:", uri=True)
    for number, path in enumerate(existing):
        merged.execute("ATTACH DATABASE ? AS source", (f"{path.resolve().as_uri()}?mode=ro",))
        try:
            for table in MERGED_TABLES:
                copy_table(merged, table, number)
            merged.commit()
        finally:
            merged.rollback()
            merged.execute("DETACH DATABASE source")
    return merged


def copy_table(merged: sqlite3.Connection, table: str, number: int) -> None:
    source_columns = [row[1] for row in merged.execute(f"PRAGMA source.table_info({table})")]
    if not source_columns:
        return
    target_columns = [row[1] for row in merged.execute(f"PRAGMA main.table_info({table})")]
    if not target_columns:
        merged.execute(f"CREATE TABLE main.{table} AS SELECT * FROM source.{table} WHERE 0")
        target_columns = source_columns
    selected = []
    for column in target_columns:
        if column not in source_columns:
            selected.append("NULL")
        elif number and (table, column) in {("sessions", "id"), ("messages", "session_id")}:
            selected.append(f"'{number}:' || \"{column}\"")
        elif number and (table, column) == ("messages", "id"):
            selected.append(f"\"{column}\" + {number * MESSAGE_ID_OFFSET}")
        else:
            selected.append(f'"{column}"')
    names = ", ".join(f'"{column}"' for column in target_columns)
    merged.execute(
        f"INSERT INTO main.{table} ({names}) SELECT {', '.join(selected)} FROM source.{table}"
    )
