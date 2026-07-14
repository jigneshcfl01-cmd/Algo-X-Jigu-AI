# Security Policy

## Supported Versions

Security fixes are applied to active development branches and production release branches.

## Reporting a Vulnerability

Report vulnerabilities privately to the project owner. Do not open public issues for sensitive security reports.

Include:

- Affected component
- Reproduction steps
- Potential impact
- Suggested mitigation, if known

## Security Standards

- Secrets must never be committed.
- Broker tokens and API keys must be encrypted at rest.
- All APIs must enforce authentication, authorization, tenant isolation, validation, rate limits, and audit logging.
- Trading-critical paths must use idempotency and duplicate order protection.

