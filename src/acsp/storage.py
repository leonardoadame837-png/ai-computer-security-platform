"""Local SQLite event store with conservative filesystem permissions."""

from __future__ import annotations

import json
import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def data_directory() -> Path:
    configured = os.environ.get("ACSP_DATA_DIR")
    path = Path(configured).expanduser() if configured else Path.home() / ".acsp" / "data"
    path.mkdir(parents=True, exist_ok=True)
    if os.name == "posix":
        path.chmod(0o700)
    return path


def database_path() -> Path:
    return data_directory() / "security.db"


def connect(path: Path | None = None) -> sqlite3.Connection:
    target = path or database_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(target)
    if os.name == "posix" and target.exists():
        target.chmod(0o600)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    initialize(connection)
    return connection


def initialize(connection: sqlite3.Connection) -> None:
    connection.executescript(
        """
        CREATE TABLE IF NOT EXISTS devices (
            device_id TEXT PRIMARY KEY,
            platform TEXT NOT NULL,
            inventory_json TEXT NOT NULL,
            first_seen_utc TEXT NOT NULL,
            last_seen_utc TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS security_events (
            event_id INTEGER PRIMARY KEY AUTOINCREMENT,
            device_id TEXT NOT NULL REFERENCES devices(device_id),
            event_type TEXT NOT NULL,
            severity TEXT NOT NULL CHECK (severity IN ('info','low','medium','high','critical')),
            occurred_at_utc TEXT NOT NULL,
            details_json TEXT NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_events_time ON security_events(occurred_at_utc DESC);
        """
    )
    connection.commit()


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def upsert_device(connection: sqlite3.Connection, device_id: str, inventory: dict[str, str]) -> None:
    now = utc_now()
    payload = json.dumps(inventory, sort_keys=True)
    connection.execute(
        """INSERT INTO devices(device_id, platform, inventory_json, first_seen_utc, last_seen_utc)
           VALUES (?, ?, ?, ?, ?)
           ON CONFLICT(device_id) DO UPDATE SET
             platform=excluded.platform,
             inventory_json=excluded.inventory_json,
             last_seen_utc=excluded.last_seen_utc""",
        (device_id, inventory.get("platform", "Unknown"), payload, now, now),
    )
    connection.commit()


def add_event(
    connection: sqlite3.Connection,
    device_id: str,
    event_type: str,
    severity: str,
    details: dict[str, Any],
) -> int:
    if severity not in {"info", "low", "medium", "high", "critical"}:
        raise ValueError("Invalid event severity")
    cursor = connection.execute(
        """INSERT INTO security_events(device_id, event_type, severity, occurred_at_utc, details_json)
           VALUES (?, ?, ?, ?, ?)""",
        (device_id, event_type, severity, utc_now(), json.dumps(details, sort_keys=True)),
    )
    connection.commit()
    return int(cursor.lastrowid)


def recent_events(connection: sqlite3.Connection, limit: int = 20) -> list[dict[str, Any]]:
    if not 1 <= limit <= 200:
        raise ValueError("limit must be between 1 and 200")
    rows = connection.execute(
        "SELECT * FROM security_events ORDER BY event_id DESC LIMIT ?", (limit,)
    ).fetchall()
    return [dict(row) for row in rows]
