<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-en-dark.svg">
  <img alt="JSON-LD-CARLOS-ULISSES-FLORES: The graph ulissesflores.com publishes about Carlos Ulisses Flores: 43 nodes, one Person with 15 sameAs links; copied on 2026-12-23 and checked by a script." src="assets/brand/banner-en-light.svg" width="100%">
</picture>

**The structured data that ulissesflores.com publishes about its author, kept as a dated copy that a script can check: 43 nodes, one Person, 15 `sameAs` links.**

**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

[![CI](https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES/actions/workflows/ci.yml)
![data and text: CC BY 4.0](https://img.shields.io/badge/data%20%26%20text-CC--BY--4.0-0f766e)
![code: MIT](https://img.shields.io/badge/code-MIT-0f766e)
![Python 3.12](https://img.shields.io/badge/python-3.12-0f766e)
![captured 2026-12-23](https://img.shields.io/badge/captured-2026--12--23-c2410c)

</div>

> [!IMPORTANT]
> **Finding.** The graph that https://ulissesflores.com/ published on **2026-12-23 (11:50 UTC)** has **43 nodes** (the top-level entries of
> `@graph`): one Person with **15 `sameAs` links** and **13 `identifier` entries** (ORCID and Lattes among them),
> organisations (a government body among them), credentials, universities, occupations, one professional service and the website nodes.
> Three contact fields of an organisation were left out of the copy; the rest is the graph as the page published it, and the
> SHA-256 of the copy is recorded in `capture.json`.

> [!WARNING]
> **A dated copy, not the page, and not a certificate of truth.** The site is the source; this copy dates from the capture and
> may differ from the live page today. The repository checks the **form** of the graph and its **identity with the capture**. It
> does not check that each statement is true or that each address still answers.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-en-dark.svg">
  <img alt="43 top-level nodes in the graph, one of them the Person; 20 properties on the single Person node (the keywords @id and @type are not counted); 15 sameAs links from the Person to profiles and pages; 3 contact fields of an organisation left out of this copy" src="assets/brand/cards-en-light.svg" width="100%">
</picture>

This repository accompanies no article. Its source is the home page of <https://ulissesflores.com/>, whose first
`application/ld+json` block carries a schema.org graph: the person, and the organisations, credentials, occupations and websites
described around the person.

## What this contributes

1. **A copy that can be cited and compared.** `person.jsonld` is the graph as captured, pretty-printed, with the capture date and
   two hashes in `capture.json`: one of the block as published and one of the copy.
2. **Disambiguation data in one place.** The identifiers (13 entries, ORCID and Lattes among them), the 15 `sameAs` links and the graph's own
   disambiguation properties, available to programs without scraping the page.
3. **A check that runs offline.** `scripts/validate.py` confirms the form of the graph and its identity with the capture, and
   `tests_readme/` checks the opening, the Finding, the table counts and the pictures against the file.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-en-dark.svg">
  <img alt="The top-level nodes of the graph, by schema.org type: WebSite 15; EducationalOccupationalCredential 9; CollegeOrUniversity 7; Organization 6; Occupation 3; Person 1; Other 2" src="assets/brand/chart-en-light.svg" width="100%">
</picture>

## See it work

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/validate-dark.gif">
  <img alt="Terminal recording: python3 -I scripts/validate.py prints OK and the hash of the graph; the README tests then pass" src="assets/demo/validate-light.gif" width="760">
</picture>
</p>

## At a glance

| | |
|---|---|
| Source | the first `application/ld+json` block of the home page of https://ulissesflores.com/ |
| Captured | 2026-12-23, 11:50 UTC |
| Left out of the copy | 3 contact fields of an organisation, listed with the reason in `capture.json` |
| Graph | 43 nodes, one of them the Person |
| Hash | SHA-256 of the canonical form, in `capture.json` (`canonical_sha256`) |
| Code | Python 3 standard library only |
| Licence | data and text CC BY 4.0, code MIT |

## Quick start

```bash
git clone https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES.git
cd JSON-LD-CARLOS-ULISSES-FLORES
python3 -I scripts/validate.py
python3 -I -m unittest discover -s tests_readme
```

Expected output:

```text
NOTE plain http address kept as published: http://lattes.cnpq.br/6905246706890561
OK 1b47c4136e33447a49e86ee3aa2880c03ca2157eadcae45fb280c8ba6a6bb0ff
.....................
----------------------------------------------------------------------
Ran 21 tests in 0.02s

OK
```

The `NOTE` line is not a failure: the site itself publishes that one address with plain `http`, and the copy keeps it as
published.

## Results

**What the graph contains.** The 43 top-level nodes by schema.org type
([`capture.json`](capture.json) and [`person.jsonld`](person.jsonld) are the only inputs):

| Type | Nodes | What they are |
|---|---:|---|
| `WebSite` | 15 | website records: the home page (listed twice) and the other websites named in the graph |
| `EducationalOccupationalCredential` | 9 | degrees and programmes (one in progress), extension courses, an internship and digital credentials |
| `CollegeOrUniversity` | 7 | the institutions behind the credentials |
| `Organization` | 6 | records typed `Organization` |
| `Occupation` | 3 | occupations of the Person |
| `Person` | 1 | the person the site is about |
| Other | 2 | a government organisation and a professional service |

**What the Person points to.** Every `@id` reference of the Person resolves to a node of the graph (a test checks it).

| Property | Entries | Points to |
|---|---:|---|
| `sameAs` | 15 | profiles and pages, the home page among them |
| `identifier` | 13 | identifiers (ORCID and Lattes among them) and scores |
| `hasCredential` | 9 | credential nodes |
| `alumniOf` | 7 | university nodes |
| `memberOf` | 6 | organisation nodes |
| `affiliation` | 6 | organisation nodes |
| `hasOccupation` | 3 | occupation nodes |
| `knowsAbout` | 21 | topics, as plain text |

The graph declares no DOI and no list of publications: it identifies the person, it does not catalogue works.

## What is and is not claimed

| Claimed (and tested) | Not claimed |
|---|---|
| The file parses, its context is schema.org, exactly one `Person` carries the ORCID 0000-0002-6034-7765 and no two top-level nodes share an `@id` | That any statement in the graph is true: titles, dates, credentials, affiliations |
| `person.jsonld` is the graph that `capture.json` records, by SHA-256 of the canonical form | That the copy equals the live page today: the site is the source of truth |
| The 3 contact fields left out are absent from the copy and listed with the reason | That the addresses in the graph answer: the repository does not query them |
| The numbers of the opening and the Finding, the counts of the two tables and the texts of the pictures are read from the file and checked by `tests_readme/` | That the properties are all valid schema.org terms: the vocabulary is not validated |

## Integrity

There is no tree seal and no third-party timestamp: the repository is small, and the offline check is the hash of the copy in `capture.json`.

```bash
python3 -I scripts/validate.py       # recomputes the hash of person.jsonld and compares it with capture.json
python3 -I -m unittest discover -s tests_readme   # numbers, pictures, five READMEs, structure of the graph
```

- `canonical_sha256` is the SHA-256 of `person.jsonld` in canonical form (`json.dumps` with sorted keys, compact separators and `ensure_ascii=False`, encoded as UTF-8); the validator recomputes it. It is the convention of this repository, not a standard canonicalisation of JSON-LD graphs.
- `published_canonical_sha256` is the same hash of the block as the page published it at the capture, before the three fields were removed. It is recorded, not verified offline: the original block is not in the repository.
- If the site changes, the copy is replaced by a new capture: `person.jsonld` and `capture.json` are updated together, and `python3 scripts/validate.py --record <UTC timestamp>` rewrites the capture date and the hash of the copy (not the omitted fields nor the published hash).

## Layout

```text
person.jsonld          the graph, pretty-printed, without the 3 fields listed in capture.json
capture.json           source, capture date, omitted fields and why, the two hashes
scripts/validate.py    the check that runs in CI
tests_readme/          checks the opening, the Finding, the table counts, the pictures and the graph
assets/brand/          banner, finding cards and chart drawn by code from person.jsonld; laboratory mark
assets/demo/           terminal recording of the check
docs/adr/              decisions
docs/community/        contributing guide and code of conduct in four more languages
.github/               CI, CodeQL, Scorecard, Dependabot, forms for issues and pull requests
```

## Contribute

A factual correction (with its source), a link that no longer works or a missing identifier: open an issue. The guide is in
[CONTRIBUTING.md](CONTRIBUTING.md), in English, [português](docs/community/CONTRIBUTING.pt-BR.md), [español](docs/community/CONTRIBUTING.es.md),
[italiano](docs/community/CONTRIBUTING.it.md) and [עברית](docs/community/CONTRIBUTING.he.md). The code of conduct is
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Vulnerabilities go through the private report in [SECURITY.md](SECURITY.md).

## Author

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Citation

Until a DOI is issued, cite the repository, the version and the capture (its date and hash are in `capture.json`):

```bibtex
@dataset{flores_jsonld_identity_record,
  author  = {Flores, Carlos Ulisses},
  title   = {JSON-LD identity record of Carlos Ulisses Flores},
  year    = {2026},
  version = {0.1.0},
  note    = {Capture of 2026-12-23T11:50:09Z; canonical_sha256 1b47c4136e33447a49e86ee3aa2880c03ca2157eadcae45fb280c8ba6a6bb0ff},
  url     = {https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES}
}
```

Machine-readable metadata: [`CITATION.cff`](CITATION.cff) (GitHub shows a "Cite this repository" button),
[`codemeta.json`](codemeta.json) and [`.zenodo.json`](.zenodo.json). The capture is identified by the hash in `capture.json`.

## License

Data and text: [CC BY 4.0](LICENSE). Code (`scripts/`, `assets/brand/make_brand.py`, `tests_readme/`): [MIT](LICENSES/MIT.txt), as the header
of each file says. The Codex Hash Research Laboratory mark (`assets/brand/lab-lockup-*.png`) is not covered by either licence;
see [`NOTICE`](NOTICE).

## Anchor references

- schema.org, `Person`: <https://schema.org/Person>
- JSON-LD 1.1, W3C Recommendation (2020): <https://www.w3.org/TR/json-ld11/>
- ORCID record of the author: <https://orcid.org/0000-0002-6034-7765>
