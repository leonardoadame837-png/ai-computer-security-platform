import json
import sqlite3

import pytest

from acsp.storage import add_event, connect, recent_events, upsert_device


def test_device_and_event_round_trip(tmp_path):
    db_path = tmp_path / "data" / "test.db"
    with connect(db_path) as db:
        inventory = {"platform": "TestOS", "architecture": "x86_64"}
        upsert_device(db, "device-test", inventory)
        event_id = add_event(db, "device-test", "test.event", "info", {"result": "ok"})
        events = recent_events(db)
    assert event_id == 1
    assert events[0]["event_type"] == "test.event"
    assert json.loads(events[0]["details_json"]) == {"result": "ok"}


def test_invalid_severity_rejected(tmp_path):
    with connect(tmp_path / "test.db") as db:
        upsert_device(db, "device-test", {"platform": "TestOS"})
        with pytest.raises(ValueError):
            add_event(db, "device-test", "bad.event", "urgent", {})


def test_event_limit_is_bounded(tmp_path):
    with connect(tmp_path / "test.db") as db:
        with pytest.raises(ValueError):
            recent_events(db, 5000)
