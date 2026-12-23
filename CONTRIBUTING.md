# Contributing

**English** · [Português (Brasil)](docs/community/CONTRIBUTING.pt-BR.md) · [Español](docs/community/CONTRIBUTING.es.md) · [Italiano](docs/community/CONTRIBUTING.it.md) · [עברית](docs/community/CONTRIBUTING.he.md)

Thank you for looking. This repository holds a dated copy of the structured data (JSON-LD) that https://ulissesflores.com/
publishes about its author, and a script that checks the copy.

## The check

```bash
python3 -I scripts/validate.py
```

It must print `OK`: the graph parses, the context is schema.org, there is exactly one `Person` with the author's ORCID, every
`@id` is unique and the graph is the one recorded in `capture.json`. Lint is `ruff format --check . && ruff check .`.

## Rules

1. **`person.jsonld` is a copy of what the site publishes.** Never edit it by hand; the three contact fields that `capture.json` lists under `omitted` stay out. To change a fact, change the site, capture
   the first `application/ld+json` block of the home page again, replace the file and run
   `python3 -I scripts/validate.py --record <utc-time>`.
   New functionality (a script, a check, a table) comes with a test in `tests_readme/` (`python3 -I -m unittest discover -s tests_readme`), added in the same pull request; the CI runs the suite on every pull request.
2. **No private data.** Only what the site already shows publicly; no personal paths, tokens or private e-mail addresses.

## Welcome

A factual correction (name the source of the fact), a link that no longer works, a missing identifier or language, or a
failure of the check on an unmodified copy: open a public issue.

## Security

Report vulnerabilities privately through GitHub's private vulnerability reporting; see `SECURITY.md`.

Participation is governed by the [Code of Conduct](CODE_OF_CONDUCT.md).
