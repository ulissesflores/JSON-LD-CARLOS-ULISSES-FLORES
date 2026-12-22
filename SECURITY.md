# Security policy

This repository holds a dated copy of structured identity data (JSON-LD) about the author, taken from https://ulissesflores.com/, and a validator (`scripts/validate.py`, Python standard library only). It runs no service, holds no secrets and accepts no user data.

## What counts as a security issue here

- Personal or secret data published by mistake (an address, a number, a credential).
- `scripts/validate.py` or a workflow in `.github/workflows/` that executes untrusted input or has more permission than it needs.
- A false statement in the data that could mislead about who the author is; for plain factual corrections, a public issue is enough.

## Reporting

Report a vulnerability privately at
https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES/security/advisories/new (the "Security" tab, "Report a vulnerability").
Do not open a public issue for a security problem. Please include what you saw, where, and what you expected.

## Disclosure

You can expect an acknowledgement within 14 days and a decision on whether the report is in scope within 30 days. A
confirmed vulnerability is disclosed in a public security advisory once a fix is published, or after 90 days if no fix is
possible, crediting the reporter unless they ask otherwise.

## Supported versions

Only the main branch (and what it deploys) is maintained.
