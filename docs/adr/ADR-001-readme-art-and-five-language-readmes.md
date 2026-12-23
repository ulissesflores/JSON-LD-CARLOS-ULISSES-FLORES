# ADR-001. README art and five-language README drawn from the data; numbers locked by tests

- Status: accepted
- Date: 2026-12-22

## Context

The README of this repository described the file in prose and carried no figure, no translation and no test of its own.
A reader could not tell at a glance what the graph holds, and a number written in the text could drift from the file
without anything failing. The repository has no tree seal and no sealed output: the checked artefacts are `person.jsonld`,
`capture.json` and `scripts/validate.py`, and the CI job `validate` already runs the validator.

The graph also carries personal data that the public page publishes (identifiers of several kinds, a birth year,
nationalities, places of work). Copying more of it into a README, a picture or a recording would widen the exposure of a
permanent repository without helping anyone to check the file.

## Decision

1. The banner, the four finding cards and the chart are drawn by `assets/brand/make_brand.py`, which reads
   `person.jsonld` and `capture.json` and writes `assets/brand/facts.json` and 30 SVG files (five languages, two themes).
   No number is typed by hand. The pictures show counts, the capture date and nothing else.
2. The README exists in English, Portuguese (Brazil), Spanish, Italian and Hebrew, with the same numbers, link targets,
   sections, tables and pictures.
3. The test lives in `tests_readme/test_brand_numbers.py`, not in a `tests/` folder, and the CI job `validate` runs it. It
   locks `facts.json`, every SVG byte for byte, the headline numbers per language (the Finding callout, the two result tables,
   the texts of the pictures and the date badge), the structural parity of the five files,
   the form of the graph (the schema.org context, every `@id` reference resolves, one `Person`, the three omitted contact
   fields named and absent) and that no
   README, picture or recording script holds a personal identifier value or an e-mail address.
4. The README says what the file declares and what it does not: it does not claim that a statement of the graph is true,
   that the copy equals the live page today, or that the addresses answer. These checks need the network and change with
   time, so no test can lock them.
5. `assets/demo/` holds the terminal recording of `python3 -I scripts/validate.py` and of the README tests. The recording
   needs the README tests to pass, and the tests need the recording to exist, so it is recorded twice; the second pass is
   the one kept.
6. Right-to-left lines of the Hebrew pictures start with a right-to-left mark, because a renderer can lay out a line that
   opens with a digit or a Latin word from left to right.

## Alternatives considered

- Put the test in `tests/`: there is no such folder, and creating one for a single file adds a second place to look.
- Add a tree seal: the repository is small, the two hashes in `capture.json` already identify the data, and a seal would
  have to be rebuilt after every capture.
- Show the identifiers in the README to make the profile look complete: rejected, the README describes the structure and
  the file is one click away.
- Refresh `person.jsonld` while editing the README: rejected, a new capture is a data decision with its own date and
  hash, not a documentation change.

## Consequences

- A change to `person.jsonld` or `capture.json` (a new capture) changes the numbers, so it must regenerate the pictures
  with `python3 assets/brand/make_brand.py` and update the five README files in the same pull request, or the CI fails.
- The recording prints the hash of the graph, so a new capture needs a new recording.
- The code of this change (`assets/brand/make_brand.py`, `tests_readme/`) carries the SPDX identifier MIT, as
  `scripts/validate.py` does; the text of the license is in `LICENSES/MIT.txt`.
