# ADR-002. The Best Practices answers live in a file in the repository

- Status: accepted
- Date: 2026-12-22

## Context

The OpenSSF Best Practices service (https://www.bestpractices.dev) reads a `.bestpractices.json` file at the root of a
repository and proposes its answers from it. Keeping the answers in the repository puts each justification under review
like any other change and lets a reader compare it with the code it cites. This repository is a copy of a published JSON-LD graph checked by a script, with no
releases: it is delivered continuously from `main`, so several answers are N/A or rest on the commit id.

## Decision

1. `.bestpractices.json` is added at the root. It records only criteria that are true on `main` (Met, N/A, and the
   Unmet ones for version tags, test coverage and dynamic analysis); criteria that are not measured are left out, so the file does
   not go stale when something changes.
2. The README tests are named as the test suite, next to the validator, in the guide and in the pull request template.
3. The contribution guide (five languages) and the pull request template ask for a test with new functionality, and the
   commands that run the checks are named in them.

## Alternatives considered

- Answer the questionnaire only in the web form: rejected, because the answers would sit outside the repository and could
  not be reviewed with the code.
- Cut a release only to have release notes: rejected, because the criterion allows N/A for a continuously delivered
  catalog and a release would add a version that nothing needs.

## Consequences

When the project is registered, the badge line is added to the README files in a separate change. The file is rewritten
if a criterion changes.
