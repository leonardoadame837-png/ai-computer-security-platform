# AI Computer Security Platform

A privacy-conscious, hybrid-ready endpoint security platform for Windows, macOS, and Linux. The project is designed to complement—not replace—built-in operating-system protections and established endpoint security products.

## Current status

**Milestone 1 foundation scaffold.** The first milestone provides a cross-platform local inventory collector, a local SQLite event store, a command-line interface, and automated tests. It does not yet provide malware detection, network blocking, screenshot capture, a cloud service, or a dashboard.

## Design principles

- Local-first collection; no telemetry is transmitted by this milestone.
- Explicit, visible operation; no stealth, keylogging, credential collection, or covert screen capture.
- Least privilege: run as a standard user unless a future, documented collector requires elevated permissions.
- Minimize personal data. Do not collect file contents, passwords, browser history, or private messages.
- Keep OS-specific collection behind adapter interfaces.
- Treat AI output as advisory; never let an AI model independently execute remediation.

## Requirements

- Python 3.11 or newer
- No third-party runtime dependencies for Milestone 1

## Quick start

From the repository root:

```bash
python -m venv .venv
# Install the package from the repository root:
# Windows PowerShell: .venv\Scripts\python.exe -m pip install -e ".[dev]"
# macOS/Linux: .venv/bin/python -m pip install -e ".[dev]"
# Windows PowerShell: .venv\Scripts\python.exe -m acsp status
# macOS/Linux: .venv/bin/python -m acsp status

# Collect basic system inventory and persist it locally:
.venv/Scripts/python.exe -m acsp collect   # Windows
.venv/bin/python -m acsp collect           # macOS/Linux

# View recent local events:
.venv/Scripts/python.exe -m acsp events    # Windows
.venv/bin/python -m acsp events            # macOS/Linux
```

If PowerShell blocks virtual-environment activation, do not change the machine-wide execution policy. Invoke the venv's Python executable directly as shown above.

## Data location

By default, data is stored under the user's home directory in `.acsp/data/security.db`. Override the location with `ACSP_DATA_DIR`. The database is local to the machine. A random local device identifier is stored separately; it is not derived from the host name or hardware. The application attempts to restrict the data directory, database file, and identifier to the current user on POSIX systems; Windows filesystem ACLs remain governed by the user's profile permissions.

## Commands

```text
python -m acsp status   # Show collector and platform status
python -m acsp collect  # Collect and store basic system inventory
python -m acsp events   # List recent local events
```

## Development and tests

```bash
python -m pip install -e ".[dev]"
python -m pytest
```

## Roadmap

1. **Endpoint foundation (current):** device metadata, local event persistence, tests, and cross-platform adapter boundary.
2. Detection rules and normalized security-event schema.
3. Network telemetry integration, after evaluating Rogue WiFi Defender.
4. AI-assisted event correlation and explainable risk scoring.
5. Opt-in visual inspection of user-selected screenshots.
6. Authenticated cloud enrollment, tenant isolation, and management dashboard.
7. Hardened packaging, signed updates, and cross-platform release validation.

See `docs/ARCHITECTURE.md`, `docs/SECURITY_REQUIREMENTS.md`, and `docs/THREAT_MODEL.md` before extending collectors.
