<div align="center">

# JSON-LD of Carlos Ulisses Flores

**A dated, checkable copy of the structured data that [ulissesflores.com](https://ulissesflores.com/) publishes about its author.**

[![CI](https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES/actions/workflows/ci.yml)
[![License: CC BY 4.0](https://img.shields.io/badge/license-CC%20BY%204.0-lightgrey.svg)](LICENSE)

</div>

## What this is

The home page of https://ulissesflores.com/ carries a schema.org graph (the first `application/ld+json` block): the person, the
organisations, the credentials and the websites that identify them. `person.jsonld` is a copy of that graph, minus three contact fields of the organisation (its e-mail, street address and postal code, listed under `omitted` in `capture.json`), so that search
engines, scholarly indexes and anyone who needs to tell this author apart from a namesake can read it without scraping the page.

| File | What it holds |
|---|---|
| `person.jsonld` | The graph as published, pretty-printed, without the three fields listed in `capture.json` |
| `capture.json` | Where it came from, when it was captured (UTC), the fields left out and why, and the SHA-256 of the graph in canonical form, as published and as copied |
| `scripts/validate.py` | The check that runs in CI: parses the graph, confirms the schema.org context, exactly one `Person` with the ORCID, unique `@id` values, and that the graph is the one `capture.json` records |

The capture is of 2026-12-22 (08:35 UTC). The site is the source of truth: if it changes, this copy is replaced by a new capture, not edited.

## Check it

```bash
python3 -I scripts/validate.py
```

It prints `OK` and the hash of the graph. A plain `http` address that the site itself publishes is reported as a note, not rewritten.

## Cite it

The record has a `CITATION.cff` (GitHub shows a "Cite this repository" button) and a `.zenodo.json`. Until a DOI is issued, cite
the repository and the capture hash:

```text
Flores, C. U. (2026). JSON-LD of Carlos Ulisses Flores (version 0.1.0) [Dataset].
https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES
```

## Contribute

A factual correction (with its source), a link that no longer works or a missing identifier: open an issue. The guide is in
[CONTRIBUTING.md](CONTRIBUTING.md), in English, [português](docs/community/CONTRIBUTING.pt-BR.md), [español](docs/community/CONTRIBUTING.es.md),
[italiano](docs/community/CONTRIBUTING.it.md) and [עברית](docs/community/CONTRIBUTING.he.md). Vulnerabilities go through the private
report in [SECURITY.md](SECURITY.md).

## Author and licence

Carlos Ulisses Flores ([ORCID 0000-0002-6034-7765](https://orcid.org/0000-0002-6034-7765)), Codex Hash Research Laboratory.
Licence: [CC BY 4.0](LICENSE) (the data and the text); the script `scripts/validate.py` is MIT, as its header says.
