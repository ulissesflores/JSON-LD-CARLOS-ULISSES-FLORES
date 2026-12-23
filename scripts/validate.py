# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Validate the captured JSON-LD graph of the author.

Purpose
-------
Check that ``person.jsonld`` is the graph recorded in ``capture.json`` and that it is a usable
schema.org description of the person: the file parses, the context is schema.org, there is exactly
one ``Person`` with the author's ORCID, and every ``@id`` is unique. A plain ``http`` address is
reported as a note (the graph is a copy of what the site publishes, so it is not rewritten), not as a failure.

Inputs
------
``person.jsonld`` and ``capture.json`` in the repository root. ``capture.json`` lists the fields left out of the copy.

Outputs
-------
``OK`` and exit code 0 (with a ``NOTE`` line per plain ``http`` address), or one ``FAIL`` line per problem and exit code 1.

How to run
----------
``python3 scripts/validate.py``. After a new capture of the page, ``python3 scripts/validate.py --record
<UTC timestamp>`` rewrites the date and the hash of the copy in ``capture.json``.

Status
------
Measured on the capture of 2026-12-23; no claim here is about the truth of a fact in the graph, only about
its form and its identity with the capture.

Author: Carlos Ulisses Flores, ORCID 0000-0002-6034-7765,
https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES
"""

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ORCID = "0000-0002-6034-7765"


def canonical(obj) -> str:
    """Return the canonical text of a JSON value: sorted keys, no spaces, UTF-8 characters kept."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def walk(node):
    """Yield every dict of a JSON-LD tree."""
    if isinstance(node, dict):
        yield node
        for v in node.values():
            yield from walk(v)
    elif isinstance(node, list):
        for v in node:
            yield from walk(v)


def problems(graph: dict, capture: dict) -> list[str]:
    """Return the list of problems found in the graph and its capture record."""
    out = []
    ctx = graph.get("@context")
    if "schema.org" not in json.dumps(ctx):
        out.append("@context does not name schema.org")
    nodes = [n for n in walk(graph.get("@graph", graph)) if "@type" in n]
    people = [
        n
        for n in nodes
        if n["@type"] == "Person"
        or "Person" in (n["@type"] if isinstance(n["@type"], list) else [])
    ]
    if len(people) != 1:
        out.append(f"expected one Person, found {len(people)}")
    elif ORCID not in json.dumps(people[0]):
        out.append("the Person does not carry the author's ORCID")
    for item in capture.get("omitted", []):
        if not item.get("path") or not item.get("why"):
            out.append("an entry of omitted in capture.json lacks path or why")
    ids = [n["@id"] for n in graph.get("@graph", []) if "@id" in n]
    for dup in sorted({i for i in ids if ids.count(i) > 1}):
        out.append(f"@id repeated in the graph: {dup}")
    if (
        capture.get("canonical_sha256")
        != hashlib.sha256(canonical(graph).encode("utf-8")).hexdigest()
    ):
        out.append("the graph differs from capture.json (canonical_sha256)")
    return out


def main(argv: list[str]) -> int:
    """Validate, or record a new capture when ``--record <timestamp>`` is given."""
    graph = json.loads((ROOT / "person.jsonld").read_text(encoding="utf-8"))
    cap_path = ROOT / "capture.json"
    capture = json.loads(cap_path.read_text(encoding="utf-8"))
    if argv[:1] == ["--record"] and len(argv) == 2:
        capture["captured_utc"] = argv[1]
        capture["canonical_sha256"] = hashlib.sha256(
            canonical(graph).encode("utf-8")
        ).hexdigest()
        cap_path.write_text(
            json.dumps(capture, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        print("recorded", capture["canonical_sha256"])
        return 0
    found = problems(graph, capture)
    plain = sorted(
        {
            u
            for u in re.findall(r"http://[^\"\s]+", json.dumps(graph))
            if "schema.org" not in u
        }
    )
    for u in plain:
        print("NOTE plain http address kept as published:", u)
    for p in found:
        print("FAIL", p)
    if not found:
        print("OK", capture["canonical_sha256"])
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
