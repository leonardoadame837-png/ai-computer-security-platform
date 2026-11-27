"""Command-line interface for the local endpoint foundation."""

from __future__ import annotations

import argparse
import json
import platform
import uuid
from pathlib import Path

from acsp import __version__
from acsp.platforms import collect_inventory, get_platform_name
from acsp.storage import add_event, connect, recent_events, upsert_device


def _device_id() -> str:
    """Load or create a random local ID; do not fingerprint the host name or hardware."""
    from acsp.storage import data_directory

    id_path = data_directory() / ".device_id"
    if id_path.exists():
        value = id_path.read_text(encoding="utf-8").strip()
        try:
            return str(uuid.UUID(value))
        except ValueError:
            # Replace a malformed local identifier rather than trusting its contents.
            pass
    value = str(uuid.uuid4())
    id_path.write_text(value, encoding="utf-8")
    if __import__("os").name == "posix":
        id_path.chmod(0o600)
    return value


def command_status() -> int:
    print(json.dumps({"product": "ACSP", "version": __version__, "platform": get_platform_name(), "mode": "local-only"}, indent=2))
    return 0


def command_collect() -> int:
    inventory = collect_inventory()
    device_id = _device_id()
    with connect() as db:
        upsert_device(db, device_id, inventory)
        add_event(db, device_id, "inventory.collected", "info", {"fields": sorted(inventory.keys())})
    print(json.dumps({"status": "collected", "device_id": device_id, "inventory": inventory}, indent=2))
    return 0


def command_events(limit: int) -> int:
    with connect() as db:
        events = recent_events(db, limit)
    print(json.dumps(events, indent=2))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="acsp", description="AI Computer Security Platform local agent")
    parser.add_argument("command", choices=("status", "collect", "events"))
    parser.add_argument("--limit", type=int, default=20, help="Maximum events to display (1-200)")
    args = parser.parse_args(argv)
    if args.command == "status":
        return command_status()
    if args.command == "collect":
        return command_collect()
    return command_events(args.limit)
