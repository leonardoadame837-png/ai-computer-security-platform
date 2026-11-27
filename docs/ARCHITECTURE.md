# Architecture

## Milestone 1 boundary

The initial implementation is a local-only Python package. It collects a small set of operating-system metadata through a common adapter boundary and persists an inventory snapshot plus a normalized informational event in SQLite. No outbound network requests are made.

## Target architecture

- **Endpoint agent:** OS adapters, scheduler, event normalizer, local encrypted/permission-restricted store, and authenticated outbound transport.
- **Detection layer:** deterministic rules and correlation before optional AI interpretation.
- **Cloud control plane:** identity, device enrollment, tenant-scoped APIs, policy distribution, and audit records.
- **Dashboard:** personal and organization views with tenant-aware authorization.
- **Integrations:** Microsoft security telemetry and the separately evaluated Rogue WiFi Defender modules.

## Trust boundaries

1. OS to local agent: treat collected data as untrusted input; validate and minimize it.
2. Local agent to cloud: mutually authenticated device enrollment, TLS, replay protection, bounded payloads, and revocable credentials.
3. Cloud tenant to tenant: enforce authorization server-side and at the database layer.
4. AI service: send only the minimum redacted evidence required; treat model output as untrusted advice.
5. Administrator to endpoint: privileged actions require explicit policy and approval, with audit records.

## Deferred by design

Cloud sync, REST API, dashboard, process termination, firewall changes, screenshots, and automatic remediation are not part of Milestone 1. They require separate threat modeling and tests.
