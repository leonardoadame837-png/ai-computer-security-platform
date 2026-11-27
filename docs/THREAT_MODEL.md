# Initial Threat Model

## Assets

Local event database, device identity, cloud enrollment credentials (future), organization membership, security alerts, and administrator actions.

## Threat actors

Malware running as the user, an unprivileged local user, a malicious tenant user, a compromised endpoint, a network attacker, and a malicious or manipulated data source.

## Initial risks and controls

| Risk | Initial control / planned mitigation |
|---|---|
| Local user data exposure | Store only minimal metadata; restrict local directory permissions |
| Malformed event data | Validate types, severity, and payload bounds |
| False-positive threat classification | Keep first milestone informational; later use evidence-backed rules |
| Cross-tenant data access | No cloud tenant data in milestone 1; future server-side authorization and RLS tests |
| Compromised AI output | Treat as untrusted advisory content; no autonomous remediation |
| Rogue monitoring or privacy invasion | Explicit collection scope, visible operation, opt-in visual inspection |
| Supply-chain compromise | Pin dependencies, review updates, add CI dependency scanning |

## Out of scope for Milestone 1

Network interception, exploit detection, malware quarantine, process termination, remote command execution, stealth persistence, and automatic remediation.
