# SPDX-License-Identifier: MIT
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""The README art and the five README files carry the numbers of the JSON-LD file, and only those.

Purpose
-------
Locks four things: (1) ``assets/brand/facts.json`` and every picture are what
``assets/brand/make_brand.py`` produces from ``person.jsonld`` and ``capture.json`` today;
(2) each of the five README files prints the headline numbers, the capture date and the hash,
formatted for its language; (3) the five files are structurally equal (same numbers, link targets,
sections, tables and pictures), so a translation does not drift from the English text in numbers or
structure (its meaning is checked by reading); (4) the graph is well formed, and the README files,
pictures and recording scripts leave out the values of the personal identifiers.

Inputs
------
``person.jsonld``, ``capture.json``, ``scripts/validate.py``, ``assets/brand/`` and the README files.

Outputs
-------
Standard ``unittest`` output; exit code 0 when every check passes.

How to run
----------
``python3 -I -m unittest discover -s tests_readme`` from the repository root.

Status
------
Checks the form of the file and of the README; no check here says that a statement of the graph is true.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES
"""

from __future__ import annotations

import html
import importlib.util
import json
import re
import sys
import unittest
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
BRAND = RAIZ / "assets" / "brand"
LANGS = {
    "en": "README.md",
    "pt-BR": "README.pt-BR.md",
    "es": "README.es.md",
    "it": "README.it.md",
    "he": "README.he.md",
}
ORCID = "0000-0002-6034-7765"
# Identifier kinds whose values are personal data: they stay out of the README files and the pictures.
PESSOAIS = (
    "RNS.ID (Palau)",
    "Ethereum",
    "Ethereum (Base L2)",
    "BTC",
    "PGP Fingerprint",
)
CONTATO = ("email", "streetAddress", "postalCode")


def _carrega(nome: str, caminho: Path):
    """Import a Python file by path, without putting its folder on ``sys.path``."""
    spec = importlib.util.spec_from_file_location(nome, caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


mb = _carrega("make_brand", BRAND / "make_brand.py")
validate = _carrega("validate", RAIZ / "scripts" / "validate.py")

NUM = re.compile(r"(?:(?<!\w)[−+-])?\d+(?:[.,]\d+)*")
ALVO = re.compile(r'(?:src|srcset|href)="([^"]+)"|\]\(([^)\s]+)\)')


def _json(nome: str) -> dict:
    """Read one JSON file of the repository root."""
    return json.loads((RAIZ / nome).read_text(encoding="utf-8"))


def _pessoa() -> dict:
    """Return the single ``Person`` node of the graph."""
    (pessoa,) = [
        n for n in _json("person.jsonld")["@graph"] if n.get("@type") == "Person"
    ]
    return pessoa


def _normaliza(tok: str) -> str:
    """One form for a number: no thousands separator, dot decimal, hyphen as the sign."""
    t = tok.replace("−", "-")
    if re.fullmatch(r"[-+]?\d{1,3}(?:[.,]\d{3})+", t):
        return re.sub(r"[.,]", "", t)
    return t.replace(",", ".")


def _perfil(texto: str) -> tuple[Counter, Counter, Counter]:
    """Numbers, link targets and structure of a README, comparable across languages."""
    texto = texto.replace("\u200e", "")
    sem_link = ALVO.sub(" ", texto)
    sem_link = re.sub(r"https?://\S+", " ", sem_link)
    sem_link = re.sub(r"`[^`]*`", " ", sem_link)
    nums = Counter(_normaliza(t) for t in NUM.findall(sem_link))
    alvos = Counter(
        a or b
        for a, b in ALVO.findall(texto)
        if not re.fullmatch(r"README(\.[\w-]+)?\.md", a or b)
        and "img.shields.io" not in (a or b)
        and not re.search(r"assets/brand/(banner|cards|chart)-", a or b)
    )
    linhas = texto.split("\n")
    estrutura = Counter(
        {
            "sections": sum(ln.startswith("## ") for ln in linhas),
            "table rows": sum(ln.startswith("|") for ln in linhas),
            "pictures": texto.count("<picture>"),
            "code blocks": texto.count("```") // 2,
            "callouts": sum(ln.startswith("> [!") for ln in linhas),
        }
    )
    return nums, alvos, estrutura


def _alts(texto: str) -> dict[str, str]:
    """The ``alt`` text of the banner, cards and chart pictures of a README, by kind."""
    achados = re.findall(
        r'<img alt="([^"]*)" src="assets/brand/(banner|cards|chart)-', texto
    )
    return {tipo: alt for alt, tipo in achados}


def _numeros(texto: str) -> Counter:
    """The numbers of a text, in one normal form."""
    return Counter(_normaliza(t) for t in NUM.findall(texto.replace("\u200e", "")))


def _refs(no) -> list[str]:
    """Every ``{"@id": ...}`` reference (a dict whose only key is ``@id``) in a JSON-LD tree."""
    if isinstance(no, dict):
        achados = [no["@id"]] if set(no) == {"@id"} else []
        for v in no.values():
            achados += _refs(v)
        return achados
    if isinstance(no, list):
        return [r for v in no for r in _refs(v)]
    return []


def _chaves(no) -> set[str]:
    """Every key used anywhere in a JSON tree."""
    if isinstance(no, dict):
        return set(no) | {k for v in no.values() for k in _chaves(v)}
    if isinstance(no, list):
        return {k for v in no for k in _chaves(v)}
    return set()


class TestFatosDaArte(unittest.TestCase):
    """The pictures are generated from the JSON-LD file, never typed."""

    def test_facts_json_e_o_que_o_gerador_mede_hoje(self) -> None:
        """``facts.json`` equals what ``measure()`` reads today."""
        gravado = json.loads((BRAND / "facts.json").read_text(encoding="utf-8"))
        self.assertEqual(gravado, json.loads(json.dumps(mb.measure())))

    def test_manchetes_publicadas(self) -> None:
        """The published numbers, as literals, against a recount made here."""
        f = mb.measure()
        grafo = _json("person.jsonld")["@graph"]
        pessoa = _pessoa()
        self.assertEqual(
            (
                f["nodes"],
                f["person_properties"],
                f["same_as"],
                f["identifiers"],
                f["omitted"],
            ),
            (43, 20, 15, 13, 3),
        )
        self.assertEqual(len(grafo), f["nodes"])
        self.assertEqual(
            len([k for k in pessoa if k[0] != "@"]), f["person_properties"]
        )
        self.assertEqual(len(pessoa["sameAs"]), f["same_as"])
        self.assertEqual(len(pessoa["identifier"]), f["identifiers"])
        self.assertEqual(
            f["by_type"],
            {
                "WebSite": 15,
                "EducationalOccupationalCredential": 9,
                "CollegeOrUniversity": 7,
                "Organization": 6,
                "Occupation": 3,
                "Person": 1,
                "other": 2,
            },
        )
        self.assertEqual(sum(f["by_type"].values()), f["nodes"])
        self.assertEqual(
            f["links"],
            {
                "sameAs": 15,
                "identifier": 13,
                "hasCredential": 9,
                "alumniOf": 7,
                "memberOf": 6,
                "affiliation": 6,
                "hasOccupation": 3,
                "knowsAbout": 21,
            },
        )

    def test_toda_figura_existe_nos_cinco_idiomas_e_dois_temas(self) -> None:
        """Banner, cards and chart exist for every language and theme, with a ``<title>``."""
        for lang in LANGS:
            for tema in ("light", "dark"):
                for tipo in ("banner", "cards", "chart"):
                    arq = BRAND / f"{tipo}-{lang}-{tema}.svg"
                    self.assertTrue(arq.is_file(), arq.name)
                    self.assertIn("<title>", arq.read_text(encoding="utf-8"))

    def test_figuras_sao_as_que_o_gerador_escreveria(self) -> None:
        """Every committed picture is byte-identical to what the generator draws today."""
        f = mb.measure()
        desenho = {"banner": mb.banner, "cards": mb.cards, "chart": mb.chart}
        for lang in LANGS:
            for tema in ("light", "dark"):
                for tipo, funcao in desenho.items():
                    self.assertEqual(
                        (BRAND / f"{tipo}-{lang}-{tema}.svg").read_text(
                            encoding="utf-8"
                        ),
                        funcao(mb.SPEC, lang, tema, f),
                        f"{tipo} {lang} {tema}",
                    )


class TestGrafo(unittest.TestCase):
    """The graph that the numbers are read from is well formed."""

    def test_validador_do_repositorio_nao_acha_problema(self) -> None:
        """``scripts/validate.py`` finds no problem in the graph and its capture record."""
        self.assertEqual(
            validate.problems(_json("person.jsonld"), _json("capture.json")), []
        )

    def test_toda_referencia_id_resolve_para_um_no(self) -> None:
        """Every ``@id`` reference of the graph names a node that exists in it."""
        grafo = _json("person.jsonld")
        ids = {n["@id"] for n in grafo["@graph"] if "@id" in n}
        refs = _refs(grafo)
        self.assertGreater(len(refs), 0)
        self.assertEqual([r for r in refs if r not in ids], [])

    def test_contexto_e_schema_org(self) -> None:
        """The context of the graph is exactly the schema.org context."""
        self.assertEqual(_json("person.jsonld")["@context"], "https://schema.org")

    def test_exatamente_uma_pessoa_com_o_orcid(self) -> None:
        """One ``Person`` carries the author's ORCID, as an identifier and as a ``sameAs`` link."""
        pessoas = [
            n for n in _json("person.jsonld")["@graph"] if n.get("@type") == "Person"
        ]
        self.assertEqual(len(pessoas), 1)
        valores = [
            i["value"] for i in pessoas[0]["identifier"] if i["propertyID"] == "ORCID"
        ]
        self.assertEqual(valores, [ORCID])
        self.assertIn(f"https://orcid.org/{ORCID}", pessoas[0]["sameAs"])

    def test_campos_de_contato_omitidos_nao_estao_na_copia(self) -> None:
        """The three omitted contact fields are listed in ``capture.json`` and absent from the copy."""
        self.assertEqual(len(_json("capture.json")["omitted"]), 3)
        self.assertEqual(set(CONTATO) & _chaves(_json("person.jsonld")), set())

    def test_campos_omitidos_sao_os_tres_declarados(self) -> None:
        """``capture.json`` lists exactly the three fields of the organisation named in the README."""
        caminhos = sorted(o["path"] for o in _json("capture.json")["omitted"])
        self.assertEqual(
            caminhos,
            sorted(
                [
                    "@graph[2].email",
                    "@graph[2].address.streetAddress",
                    "@graph[2].address.postalCode",
                ]
            ),
        )
        organizacao = _json("person.jsonld")["@graph"][2]
        self.assertEqual(organizacao["@id"], "https://ulissesflores.com/#codexhash")
        self.assertIn("address", organizacao)

    def test_o_grafo_nao_declara_doi(self) -> None:
        """The graph carries no DOI, so the README can say it lists no work."""
        self.assertIsNone(
            re.search(r"\b10\.\d{4,}/", (RAIZ / "person.jsonld").read_text("utf-8"))
        )


class TestReadmes(unittest.TestCase):
    """The five README files print the same published numbers."""

    def test_manchetes_em_cada_idioma(self) -> None:
        """Each README prints the counts, the capture date, the hour and the hash."""
        f = mb.measure()
        cap = _json("capture.json")
        for lang, nome in LANGS.items():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            esperado = [
                mb.fmt(f[k], lang, 0).replace("\u200e", "")
                for k in ("nodes", "person_properties", "same_as", "identifiers")
            ]
            esperado += [f["captured_date"], cap["captured_utc"][11:16] + " UTC"]
            esperado += [f["canonical_sha256"], ORCID]
            for s in esperado:
                self.assertTrue(s in texto, f"{nome} lacks {s}")

    def test_opening_hash_version_and_omitted_fields(self) -> None:
        """The opening line, the printed hash, the version and the count of omitted fields come from the files."""
        fatos = json.loads((BRAND / "facts.json").read_text(encoding="utf-8"))
        captura = json.loads((RAIZ / "capture.json").read_text(encoding="utf-8"))
        pessoa = _pessoa()
        versao = json.loads((RAIZ / "codemeta.json").read_text(encoding="utf-8"))[
            "version"
        ]
        zenodo = json.loads((RAIZ / ".zenodo.json").read_text(encoding="utf-8"))
        self.assertEqual(zenodo["version"], versao)
        self.assertIn(
            f"\nversion: {versao}\n", (RAIZ / "CITATION.cff").read_text("utf-8")
        )
        tres = {
            "en": "Three contact fields",
            "pt-BR": "Três campos de contato",
            "es": "Tres campos de contacto",
            "it": "Tre campi di contatto",
            "he": "שלושה שדות פרטי קשר",
        }
        self.assertEqual(len(captura["omitted"]), 3)
        for lang, nome in LANGS.items():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            abertura = next(x for x in texto.splitlines() if x.startswith("**"))
            self.assertEqual(
                re.findall(r"\d+", abertura),
                [str(fatos["nodes"]), str(len(pessoa["sameAs"]))],
                nome,
            )
            hashes = re.findall(r"\b[0-9a-f]{64}\b", texto)
            self.assertEqual(hashes, [captura["canonical_sha256"]] * 2, nome)
            self.assertIn(f"version = {{{versao}}}", texto, nome)
            self.assertIn(tres[lang], texto, nome)

    def test_alt_das_figuras_tem_os_numeros_do_desenho(self) -> None:
        """The ``alt`` of each picture carries the same numbers as the ``<title>`` of its SVG."""
        for lang, nome in LANGS.items():
            alts = _alts((RAIZ / nome).read_text(encoding="utf-8"))
            self.assertEqual(sorted(alts), ["banner", "cards", "chart"], nome)
            for tipo, alt in alts.items():
                svg = (BRAND / f"{tipo}-{lang}-light.svg").read_text(encoding="utf-8")
                titulo = html.unescape(
                    re.search(r"<title>(.*?)</title>", svg, re.DOTALL).group(1)
                )
                self.assertEqual(
                    _numeros(alt), _numeros(titulo), f"{nome}: alt of the {tipo}"
                )

    def test_alerta_de_achado_e_o_selo_de_data(self) -> None:
        """The Finding callout and the date badge print the numbers of ``facts.json``."""
        f = mb.measure()
        cap = _json("capture.json")
        for lang, nome in LANGS.items():
            linhas = (RAIZ / nome).read_text(encoding="utf-8").split("\n")
            ini = next(
                i for i, ln in enumerate(linhas) if ln.startswith("> [!IMPORTANT]")
            )
            fim = next(
                i for i in range(ini, len(linhas)) if not linhas[i].startswith(">")
            )
            numeros = _numeros(" ".join(linhas[ini:fim]))
            esperado = Counter(
                _normaliza(mb.fmt(f[k], lang, 0).replace("\u200e", ""))
                for k in ("nodes", "same_as", "identifiers")
            )
            self.assertEqual(
                dict(esperado - numeros), {}, f"{nome}: callout lacks a number"
            )
            self.assertTrue(
                cap["captured_utc"][11:16] + " UTC" in " ".join(linhas[ini:fim]), nome
            )
            badge = f"captured-{f['captured_date'].replace('-', '--')}"
            self.assertTrue(badge in "\n".join(linhas), f"{nome}: date badge")

    def test_tabelas_de_resultado_batem_com_os_fatos(self) -> None:
        """The two result tables print, per type and per property, the counts of ``facts.json``."""
        f = mb.measure()
        linhas = {f"| `{k}` | {n} |" for k, n in f["by_type"].items() if k != "other"}
        linhas |= {f"| `{k}` | {n} |" for k, n in f["links"].items()}
        for nome in LANGS.values():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            for linha in sorted(linhas):
                self.assertTrue(linha in texto, f"{nome} lacks the row {linha}")
            outros = f"| {f['by_type']['other']} |"
            self.assertTrue(outros in texto, nome)

    def test_contagem_de_testes_impressa(self) -> None:
        """The ``Ran N tests`` line of the Quick start is the real number of tests here."""
        n = unittest.defaultTestLoader.loadTestsFromModule(
            sys.modules[__name__]
        ).countTestCases()
        for nome in LANGS.values():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            self.assertTrue(
                f"Ran {n} tests" in texto, f"{nome}: expected 'Ran {n} tests'"
            )

    def test_seletor_de_idiomas_e_destaque_do_corrente(self) -> None:
        """The language selector links the other four files and shows the current one in bold."""
        for lang, nome in LANGS.items():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            topo = texto.split("</div>")[0]
            for outro, arq in LANGS.items():
                self.assertEqual(
                    f"]({arq})" in topo, outro != lang, f"{nome}: selector for {outro}"
                )

    def test_paridade_com_o_ingles(self) -> None:
        """Numbers, link targets and structure of each translation equal the English file's."""
        n_en, a_en, e_en = _perfil((RAIZ / LANGS["en"]).read_text(encoding="utf-8"))
        for lang, nome in LANGS.items():
            if lang == "en":
                continue
            n, a, e = _perfil((RAIZ / nome).read_text(encoding="utf-8"))
            self.assertEqual(dict(n_en - n), {}, f"{nome}: numbers missing")
            self.assertEqual(dict(n - n_en), {}, f"{nome}: numbers added")
            self.assertEqual(dict(a_en - a), {}, f"{nome}: link targets missing")
            self.assertEqual(dict(a - a_en), {}, f"{nome}: link targets added")
            self.assertEqual(dict(e_en), dict(e), f"{nome}: structure differs")

    def test_todo_arquivo_local_citado_existe(self) -> None:
        """Every local image, link or recording a README names exists in the tree."""
        for nome in LANGS.values():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            for a, b in ALVO.findall(texto):
                alvo = (a or b).split("#")[0]
                if not alvo or re.match(r"[a-z]+:", alvo):
                    continue
                self.assertTrue(
                    (RAIZ / alvo).exists(), f"{nome} names {alvo}, which does not exist"
                )

    def test_identificadores_pessoais_ficam_fora_do_readme_e_da_arte(self) -> None:
        """No README, SVG, recording script or fact file holds a restricted identifier value, the birth year or an e-mail.

        The ORCID and Lattes identifiers are public by design and are not in the restricted list. The
        recordings (GIF) are not scanned: their frames were read by eye, and they show only the output
        of the commands named in the ``.tape`` files.
        """
        pessoa = _pessoa()
        valores = [
            i["value"] for i in pessoa["identifier"] if i["propertyID"] in PESSOAIS
        ]
        valores.append(pessoa["birthDate"])
        arquivos = [RAIZ / n for n in LANGS.values()] + sorted(BRAND.glob("*.svg"))
        arquivos += sorted((RAIZ / "assets" / "demo").glob("*.tape")) + [
            BRAND / "facts.json"
        ]
        for arq in arquivos:
            texto = arq.read_text(encoding="utf-8")
            for v in valores:
                self.assertFalse(v in texto, f"{arq.name} holds a personal identifier")
            self.assertIsNone(
                re.search(r"[\w.+-]+@[\w-]+\.[\w.-]+", texto),
                f"{arq.name} holds an e-mail address",
            )


if __name__ == "__main__":
    unittest.main()
