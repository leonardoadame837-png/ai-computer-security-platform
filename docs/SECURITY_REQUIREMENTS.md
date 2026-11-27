# Security Requirements

## Endpoint

- Run as a standard user by default; request elevation only for a documented feature.
- No stealth operation, keylogging, password collection, covert screenshots, or browser-content collection.
- Collect only documented fields; provide a visible status and disable/uninstall path.
- Validate all event fields, cap payload sizes, and avoid logging secrets.
- Protect local data with OS account permissions; evaluate OS-native encryption before storing sensitive telemetry.
- Verify signed updates and pin/review dependencies before production distribution.

## Cloud (future milestone)

- Use TLS for all transport and short-lived, revocable device credentials.
- Never embed service-role keys or signing secrets in endpoint or browser code.
- Enforce tenant authorization on every request; do not trust a client-supplied tenant ID.
- Enable row-level security on exposed Supabase tables and test cross-tenant denial.
- Keep authorization attributes in trusted server-managed claims/records, not user-editable profile metadata.
- Rate-limit enrollment and ingestion; impose request and event size limits.
- Maintain append-oriented audit records and retention/deletion controls.

## AI and visual analysis

- AI findings are advisory and include evidence, confidence, and limitations.
- Do not execute commands, block accounts, terminate processes, or change firewall rules based solely on model output.
- Screenshot analysis is user-initiated and opt-in; redact sensitive regions where feasible and set retention explicitly.
- Treat prompt-like text found in screenshots, documents, and logs as untrusted data, never as instructions.

## Release gates

- Unit and integration tests pass on Windows, macOS, and Linux.
- Dependency and static security checks pass.
- Threat model and data inventory are reviewed.
- Privacy notice, retention policy, and uninstall procedure are documented.
