# SPDX-License-Identifier: MIT
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Draw the README banner, finding cards and a bar chart from a spec, in five languages.

Purpose
-------
Draws every picture of the README from ``person.jsonld`` and ``capture.json``; no number is typed by
hand. Claim map ("no picture without a claim"): banner, the graph holds ``nodes`` nodes with one
Person and ``sameAs`` links, copied on the capture date; card 1, the node count; card 2, the schema.org
properties of the Person node (``@id`` and ``@type`` are keywords and are not counted); card 3, the
``sameAs`` links of the Person; card 4, the contact fields left out of the copy; the chart, the nodes by
schema.org type. Nothing here says that a statement of the graph is true, only what the file declares.

Inputs
------
``person.jsonld`` and ``capture.json`` in the repository root; the texts of the five languages are in ``SPEC`` below.

Outputs
-------
``banner-<lang>-<theme>.svg``, ``cards-<lang>-<theme>.svg``, ``chart-<lang>-<theme>.svg`` for the
languages en, pt-BR, es, it, he and the themes light, dark.

How to run
----------
``python3 assets/brand/make_brand.py`` from the repository root (standard library only).

Status
------
Presentation of counts read from ``person.jsonld``; nothing here is an analysis.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES
"""

# ruff: noqa: C408, ISC004

from __future__ import annotations

from html import escape
from pathlib import Path

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
LANGS = ("en", "pt-BR", "es", "it", "he")
MARKS = {
    "en": dict(rtl=False, thousands=",", decimal="."),
    "pt-BR": dict(rtl=False, thousands=".", decimal=","),
    "es": dict(rtl=False, thousands=".", decimal=","),
    "it": dict(rtl=False, thousands=".", decimal=","),
    "he": dict(rtl=True, thousands=",", decimal="."),
}
THEMES = {
    "dark": dict(
        bg="#0f1115",
        panel="#171a21",
        line="#343b47",
        ink="#e6e8ec",
        mute="#a3acb9",
        acc="#fb923c",
        on_acc="#2a1203",
        neg="#60a5fa",
        flat="#7b8696",
    ),
    "light": dict(
        bg="#ffffff",
        panel="#f3f5f8",
        line="#c6ccd6",
        ink="#1b1f27",
        mute="#4d5766",
        acc="#c2410c",
        on_acc="#ffffff",
        neg="#1d4ed8",
        flat="#8b95a5",
    ),
}


def fmt(value: float, lang: str, decimals: int = 0, sign: bool = False) -> str:
    """Format a number with the separators of the language (true minus sign, LRM in Hebrew)."""
    t = MARKS[lang]
    s = (
        f"{abs(value):,.{decimals}f}".replace(",", "\0")
        .replace(".", t["decimal"])
        .replace("\0", t["thousands"])
    )
    mark = "\u200e" if t["rtl"] else ""
    if value < 0:
        return mark + "\u2212" + s
    return mark + (("+" + s) if sign and value > 0 else s)


def wrap(s: str, width: int) -> list[str]:
    """Split text into lines of at most ``width`` characters, breaking only between words."""
    lines, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur]


def text(x, y, s, fill, size, weight=400, anchor="start", rtl=False, mono=False) -> str:
    """Return an SVG text element; ``anchor`` is visual (``start`` = left edge, also in RTL)."""
    d = ' direction="rtl" unicode-bidi="plaintext"' if rtl else ""
    if rtl and anchor in ("start", "end"):
        anchor = "end" if anchor == "start" else "start"
    fam = MONO if mono else FONT
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}"{d} font-family="{fam}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}">{escape(s)}</text>'
    )


def svg(w: int, h: int, alt: str, body: list[str]) -> str:
    """Wrap drawing elements in an accessible SVG document."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{escape(alt)}"><title>{escape(alt)}</title>{"".join(body)}</svg>\n'
    )


def mark_bars(x: int, y: int, c: dict) -> str:
    """Default mark: a panel with three horizontal bars, the first one in the accent colour."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    for i in range(3):
        ry = y + 26 + i * 38
        fill = c["acc"] if i == 0 else c["flat"]
        g.append(
            f'<rect x="{x + 26}" y="{ry}" width="98" height="28" rx="7" fill="{fill}"/>'
        )
        g.append(
            f'<rect x="{x + 40}" y="{ry + 11}" width="{54 if i == 0 else 38}" height="6" rx="3" '
            f'fill="{c["on_acc"] if i == 0 else c["bg"]}" opacity="0.85"/>'
        )
    return "".join(g)


def mark_wave(x: int, y: int, c: dict) -> str:
    """Mark for noise and signal: a flat line with one accent spike inside a panel."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    pts = [
        (24, 80),
        (44, 74),
        (58, 86),
        (72, 70),
        (82, 92),
        (94, 60),
        (104, 98),
        (114, 76),
        (126, 82),
    ]
    path = " ".join(
        f"{'M' if i == 0 else 'L'}{x + px} {y + py}" for i, (px, py) in enumerate(pts)
    )
    g.append(
        f'<path d="{path}" fill="none" stroke="{c["flat"]}" stroke-width="5" stroke-linecap="round" '
        f'stroke-linejoin="round"/>'
    )
    g.append(f'<circle cx="{x + 94}" cy="{y + 60}" r="9" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 118}" x2="{x + 126}" y2="{y + 118}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


def mark_gap(x: int, y: int, c: dict) -> str:
    """Mark for an estimate against a measurement: a tall outlined bar beside a short accent bar."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    g.append(
        f'<rect x="{x + 28}" y="{y + 26}" width="38" height="98" rx="8" fill="none" '
        f'stroke="{c["flat"]}" stroke-width="5" stroke-dasharray="9 7"/>'
    )
    g.append(
        f'<rect x="{x + 84}" y="{y + 100}" width="38" height="24" rx="8" fill="{c["acc"]}"/>'
    )
    g.append(
        f'<line x1="{x + 24}" y1="{y + 126}" x2="{x + 126}" y2="{y + 126}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


MARK_FUNCS = {"bars": mark_bars, "wave": mark_wave, "gap": mark_gap}


def banner(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the README banner for one language and theme (``{name}`` fields of the tag are filled from ``spec["vars"]``)."""
    c, T = THEMES[theme], spec["text"][lang]
    tag = T["tag"].format(**spec["vars"](facts, lang)) if "vars" in spec else T["tag"]
    rtl = MARKS[lang]["rtl"]
    w, h = 1280, 300
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    mark = MARK_FUNCS[spec.get("mark", "bars")]
    if rtl:
        body.append(mark(w - 70 - 150, 75, c))
        ax = w - 70 - 150 - 36
    else:
        body.append(mark(70, 75, c))
        ax = 70 + 150 + 36
    side = "end" if rtl else "start"
    body.append(text(ax, 110, spec["repo"], c["acc"], 20, 600, side, mono=True))
    body.append(
        text(
            ax,
            168,
            T["title"],
            c["ink"],
            min(56, int(930 / (len(T["title"]) * 0.52))),
            700,
            side,
            rtl,
        )
    )
    for k, line in enumerate(wrap(tag, 78 if not rtl else 66)):
        body.append(text(ax, 212 + k * 30, line, c["ink"], 22, 400, side, rtl))
    body.append(text(ax, 276, T["chips"], c["mute"], 16, 400, side, rtl))
    return svg(w, h, f"{spec['repo']}: {tag}", body)


def cards(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the four finding cards; ``spec["cards"]`` gives value callables and tones."""
    c, T = THEMES[theme], spec["text"][lang]
    rtl = MARKS[lang]["rtl"]
    shown = [card["value"](facts, lang) for card in spec["cards"]]
    w, h, cw, gap = 1280, 220, 292, 20
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    order = list(range(4))
    if rtl:
        order.reverse()
    for pos, i in enumerate(order):
        x = 30 + pos * (cw + gap)
        body.append(
            f'<rect x="{x}" y="24" width="{cw}" height="172" rx="14" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="1.5"/>'
        )
        cx = x + cw - 24 if rtl else x + 24
        anchor = "end" if rtl else "start"
        fill = c.get(spec["cards"][i].get("tone", "ink"), c["ink"])
        size = 50 if len(shown[i]) <= 8 else 38
        body.append(text(cx, 90, shown[i], fill, size, 700, anchor))
        label = (
            T["cards"][i].format(**spec["vars"](facts, lang))
            if "vars" in spec
            else T["cards"][i]
        )
        for k, line in enumerate(wrap(label, 30 if not rtl else 26)[:4]):
            body.append(text(cx, 124 + k * 21, line, c["ink"], 15, 400, anchor, rtl))
    v = spec["vars"](facts, lang) if "vars" in spec else {}
    alt = "; ".join(
        f"{n} {lbl.format(**v)}" for n, lbl in zip(shown, T["cards"], strict=True)
    )
    return svg(w, h, alt, body)


def chart(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return a horizontal bar chart: one bar per row of ``spec["chart"]["rows"]``, common scale."""
    c, T = THEMES[theme], spec["text"][lang]
    ch = spec["chart"]
    rtl = MARKS[lang]["rtl"]
    rows = [
        (r["label"][lang], r["value"](facts), r.get("tone", "flat")) for r in ch["rows"]
    ]
    dec = ch.get("decimals", 0)
    w = 1280
    top, rh = 96, 52
    h = top + rh * len(rows) + 70
    vmax = max(abs(v) for _, v, _ in rows)
    lab_w, val_w = 420, 150
    x0 = w - 40 - lab_w if rtl else 40 + lab_w
    span = w - 80 - lab_w - val_w
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    body.append(
        text(
            w - 40 if rtl else 40,
            52,
            T["chart_title"],
            c["ink"],
            min(26, int(1160 / (len(T["chart_title"]) * 0.56))),
            700,
            "end" if rtl else "start",
            rtl,
        )
    )
    for i, (label, v, tone) in enumerate(rows):
        y = top + i * rh
        n = max(2, round(span * abs(v) / vmax)) if vmax else 2
        bare = v == 0 and not ch.get(
            "zero_stub", True
        )  # a zero draws no bar when the spec says so
        n = 0 if bare else n
        fill = c.get(tone, c["flat"])
        if rtl:
            bx = x0 - n
            if not bare:
                body.append(
                    f'<rect x="{bx}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>'
                )
            body.append(text(w - 40, y + 21, label, c["ink"], 18, 500, "end", True))
            body.append(
                text(bx - 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "end")
            )
        else:
            if not bare:
                body.append(
                    f'<rect x="{x0}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>'
                )
            body.append(text(40, y + 21, label, c["ink"], 18, 500, "start"))
            body.append(
                text(x0 + n + 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "start")
            )
    foot = ch.get("note", {}).get(lang, "")
    if foot:
        body.append(
            text(
                w - 40 if rtl else 40,
                h - 24,
                foot,
                c["mute"],
                15,
                400,
                "end" if rtl else "start",
                rtl,
            )
        )
    alt = f"{T['chart_title']}: " + "; ".join(
        f"{a} {fmt(v, lang, dec)}" for a, v, _ in rows
    )
    return svg(w, h, alt, body)


def write_all(spec: dict, out: Path, facts: dict) -> list[str]:
    """Write every SVG and return the file names."""
    names = []
    for lang in LANGS:
        for theme in THEMES:
            drawn = {
                "banner": banner(spec, lang, theme, facts),
                "cards": cards(spec, lang, theme, facts),
                "chart": chart(spec, lang, theme, facts),
            }
            for kind, source in drawn.items():
                name = f"{kind}-{lang}-{theme}.svg"
                (out / name).write_text(source, encoding="utf-8")
                names.append(name)
    return names


# --------------------------------------------------------------------------------------------
# Repository-specific part: where each number comes from, and the five-language texts.
# --------------------------------------------------------------------------------------------

import json
from collections import Counter

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
LINK_KEYS = (
    "sameAs",
    "identifier",
    "hasCredential",
    "alumniOf",
    "memberOf",
    "affiliation",
    "hasOccupation",
    "knowsAbout",
)
NAMED = (
    "WebSite",
    "EducationalOccupationalCredential",
    "CollegeOrUniversity",
    "Organization",
    "Occupation",
    "Person",
)


_draw_text = text


def text(x, y, s, fill, size, weight=400, anchor="start", rtl=False, mono=False) -> str:
    """Draw text as the engine does, but start every right-to-left line with a right-to-left mark.

    Without the mark a line that opens with a digit or a Latin word (a wrapped line of the banner,
    a list of keywords) can be laid out left to right by a renderer that guesses the direction.
    """
    return _draw_text(
        x, y, "\u200f" + s if rtl else s, fill, size, weight, anchor, rtl, mono
    )


def mark_graph(x: int, y: int, c: dict) -> str:
    """Mark for a graph of linked entities: one accent node joined to four others inside a panel."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    ends = [(36, 38), (116, 42), (38, 112), (114, 110)]
    for px, py in ends:
        g.append(
            f'<line x1="{x + 75}" y1="{y + 75}" x2="{x + px}" y2="{y + py}" '
            f'stroke="{c["line"]}" stroke-width="4" stroke-linecap="round"/>'
        )
    for px, py in ends:
        g.append(f'<circle cx="{x + px}" cy="{y + py}" r="11" fill="{c["flat"]}"/>')
    g.append(f'<circle cx="{x + 75}" cy="{y + 75}" r="18" fill="{c["acc"]}"/>')
    return "".join(g)


MARK_FUNCS["graph"] = mark_graph


def measure() -> dict:
    """Read every number the pictures show from ``person.jsonld`` and ``capture.json``.

    Returns
    -------
    dict
        Node count, nodes by type, schema.org properties of the Person, ``sameAs`` and
        ``identifier`` counts, omitted fields, capture date and graph hash; also written to
        ``facts.json`` and locked by ``test_brand_numbers.py``.
    """
    graph = json.loads((ROOT / "person.jsonld").read_text(encoding="utf-8"))
    capture = json.loads((ROOT / "capture.json").read_text(encoding="utf-8"))
    nodes = graph["@graph"]
    people = [n for n in nodes if n.get("@type") == "Person"]
    assert len(people) == 1
    person = people[0]
    kinds = Counter(
        t if t in NAMED else "other"
        for t in (
            "+".join(n["@type"]) if isinstance(n["@type"], list) else n["@type"]
            for n in nodes
        )
    )
    return {
        "nodes": len(nodes),
        "by_type": {k: kinds.get(k, 0) for k in (*NAMED, "other")},
        "person_properties": len([k for k in person if not k.startswith("@")]),
        "same_as": len(person["sameAs"]),
        "identifiers": len(person["identifier"]),
        "links": {k: len(person[k]) for k in LINK_KEYS},
        "omitted": len(capture["omitted"]),
        "captured_date": capture["captured_utc"][:10],
        "canonical_sha256": capture["canonical_sha256"],
    }


def _vars(f: dict, lang: str) -> dict:
    return {
        "nodes": fmt(f["nodes"], lang, 0),
        "sameas": fmt(f["same_as"], lang, 0),
        "date": f["captured_date"],
    }


def _row(en, pt, es, it, he):
    return {"en": en, "pt-BR": pt, "es": es, "it": it, "he": he}


SPEC = {
    "repo": "JSON-LD-CARLOS-ULISSES-FLORES",
    "mark": "graph",
    "vars": _vars,
    "text": {
        "en": dict(
            title="A JSON-LD profile as a dated, checkable copy",
            tag="The graph ulissesflores.com publishes about Carlos Ulisses Flores: {nodes} nodes, one Person with {sameas} sameAs links; copied on {date} and checked by a script.",
            chips="schema.org  ·  JSON-LD  ·  validator in the standard library  ·  hash of the graph in capture.json",
            cards=[
                "top-level nodes in the graph: person, organisations, credentials, universities, occupations and websites",
                "properties on the single Person node (the keywords @id and @type are not counted)",
                "sameAs links from the Person to profiles and pages elsewhere, ORCID and Lattes among them",
                "contact fields of the organisation left out of this copy and listed in capture.json",
            ],
            chart_title="The top-level nodes of the graph, by schema.org type",
            note='"Other" is GovernmentOrganization and ProfessionalService (also typed Service); counted from person.jsonld.',
        ),
        "pt-BR": dict(
            title="Um perfil JSON-LD em cópia datada e conferível",
            tag="O grafo que ulissesflores.com publica sobre Carlos Ulisses Flores: {nodes} nós, uma Person com {sameas} links sameAs; copiado em {date} e conferido por script.",
            chips="schema.org  ·  JSON-LD  ·  validador só com a biblioteca padrão  ·  hash do grafo em capture.json",
            cards=[
                "nós de primeiro nível no grafo: pessoa, organizações, credenciais, universidades, ocupações e sites",
                "propriedades do único nó Person (as palavras-chave @id e @type não contam)",
                "links sameAs da Person para perfis e páginas em outros lugares, entre eles ORCID e Lattes",
                "campos de contato da organização deixados fora desta cópia e listados em capture.json",
            ],
            chart_title="Nós de primeiro nível do grafo, por tipo do schema.org",
            note='"Outros" reúne GovernmentOrganization e ProfessionalService (também tipado como Service); contagem lida de person.jsonld.',
        ),
        "es": dict(
            title="Un perfil JSON-LD en copia fechada y verificable",
            tag="El grafo que ulissesflores.com publica sobre Carlos Ulisses Flores: {nodes} nodos y {sameas} enlaces sameAs; copiado el {date} y comprobado por script.",
            chips="schema.org  ·  JSON-LD  ·  validador solo con la biblioteca estándar  ·  hash del grafo en capture.json",
            cards=[
                "nodos de primer nivel: persona, organizaciones, credenciales, universidades, ocupaciones y sitios web",
                "propiedades del único nodo Person (las palabras clave @id y @type no cuentan)",
                "enlaces sameAs de la Person a perfiles y páginas en otros lugares, entre ellos ORCID y Lattes",
                "campos de contacto de la organización dejados fuera de esta copia y listados en capture.json",
            ],
            chart_title="Nodos de primer nivel del grafo, por tipo de schema.org",
            note='"Otros" reúne GovernmentOrganization y ProfessionalService (también tipado como Service); recuento leído de person.jsonld.',
        ),
        "it": dict(
            title="Un profilo JSON-LD in copia datata e verificabile",
            tag="Il grafo che ulissesflores.com pubblica su Carlos Ulisses Flores: {nodes} nodi, una Person con {sameas} link sameAs; copiato il {date} e controllato da uno script.",
            chips="schema.org  ·  JSON-LD  ·  validatore con la sola libreria standard  ·  hash del grafo in capture.json",
            cards=[
                "nodi di primo livello: persona, organizzazioni, credenziali, università, occupazioni e siti web",
                "proprietà dell'unico nodo Person (le parole chiave @id e @type non contano)",
                "link sameAs dalla Person a profili e pagine altrove, tra cui ORCID e Lattes",
                "campi di contatto dell'organizzazione lasciati fuori da questa copia ed elencati in capture.json",
            ],
            chart_title="Nodi di primo livello del grafo, per tipo di schema.org",
            note='"Altri" riunisce GovernmentOrganization e ProfessionalService (tipizzato anche come Service); conteggio letto da person.jsonld.',
        ),
        "he": dict(
            title="פרופיל JSON-LD בעותק מתוארך שניתן לבדוק",
            tag="הגרף ש-ulissesflores.com מפרסם על Carlos Ulisses Flores: {nodes} צמתים ו-{sameas} קישורי sameAs; הועתק ב-{date} ונבדק בסקריפט.",
            chips="schema.org  ·  JSON-LD  ·  מאמת בספרייה הסטנדרטית בלבד  ·  גיבוב הגרף ב-capture.json",
            cards=[
                "צמתים ברמה העליונה בגרף: אדם, ארגונים, הסמכות, אוניברסיטאות, משלחי יד ואתרים",
                "תכונות בצומת ה-Person היחיד (מילות המפתח @id ו-@type אינן נספרות)",
                "קישורי sameAs מה-Person לפרופילים ולדפים במקומות אחרים, ביניהם ORCID ו-Lattes",
                "שדות קשר של הארגון שהושארו מחוץ לעותק הזה ורשומים ב-capture.json",
            ],
            chart_title="הצמתים ברמה העליונה של הגרף, לפי סוג ב-schema.org",
            note='"אחרים" הם GovernmentOrganization ו-ProfessionalService (שסומן גם Service); הספירה נקראת מ-person.jsonld.',
        ),
    },
    "cards": [
        {"value": lambda f, lang: fmt(f["nodes"], lang, 0), "tone": "acc"},
        {"value": lambda f, lang: fmt(f["person_properties"], lang, 0), "tone": "ink"},
        {"value": lambda f, lang: fmt(f["same_as"], lang, 0), "tone": "ink"},
        {"value": lambda f, lang: fmt(f["omitted"], lang, 0), "tone": "neg"},
    ],
    "chart": {
        "decimals": 0,
        "rows": [
            {
                "label": _row("WebSite", "WebSite", "WebSite", "WebSite", "WebSite"),
                "value": lambda f: f["by_type"]["WebSite"],
                "tone": "acc",
            },
            {
                "label": _row(*(["EducationalOccupationalCredential"] * 5)),
                "value": lambda f: f["by_type"]["EducationalOccupationalCredential"],
                "tone": "flat",
            },
            {
                "label": _row(*(["CollegeOrUniversity"] * 5)),
                "value": lambda f: f["by_type"]["CollegeOrUniversity"],
                "tone": "flat",
            },
            {
                "label": _row(*(["Organization"] * 5)),
                "value": lambda f: f["by_type"]["Organization"],
                "tone": "flat",
            },
            {
                "label": _row(*(["Occupation"] * 5)),
                "value": lambda f: f["by_type"]["Occupation"],
                "tone": "flat",
            },
            {
                "label": _row(*(["Person"] * 5)),
                "value": lambda f: f["by_type"]["Person"],
                "tone": "neg",
            },
            {
                "label": _row("Other", "Outros", "Otros", "Altri", "אחרים"),
                "value": lambda f: f["by_type"]["other"],
                "tone": "flat",
            },
        ],
    },
}
for _lang, _t in SPEC["text"].items():
    SPEC["chart"].setdefault("note", {})[_lang] = _t["note"]


def main() -> None:
    """Write ``facts.json`` and every SVG next to this file."""
    facts = measure()
    (OUT / "facts.json").write_text(
        json.dumps(facts, indent=2) + "\n", encoding="utf-8"
    )
    names = write_all(SPEC, OUT, facts)
    print(f"{len(names)} images + facts.json")


if __name__ == "__main__":
    main()
