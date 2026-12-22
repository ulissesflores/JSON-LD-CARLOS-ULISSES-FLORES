<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-es-dark.svg">
  <img alt="JSON-LD-CARLOS-ULISSES-FLORES: el grafo que ulissesflores.com publica sobre Carlos Ulisses Flores tiene 43 nodos, una Person con 15 enlaces sameAs; copiado el 2026-12-22 y comprobado por script." src="assets/brand/banner-es-light.svg" width="100%">
</picture>

**Los datos estructurados que ulissesflores.com publica sobre Carlos Ulisses Flores, guardados en una copia fechada que un script puede comprobar: 43 nodos, una Person, 15 enlaces `sameAs`.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

[![CI](https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES/actions/workflows/ci.yml)
![datos y texto: CC BY 4.0](https://img.shields.io/badge/data%20%26%20text-CC--BY--4.0-0f766e)
![código: MIT](https://img.shields.io/badge/code-MIT-0f766e)
![Python 3.12](https://img.shields.io/badge/python-3.12-0f766e)
![capturado el 2026-12-22](https://img.shields.io/badge/captured-2026--12--22-c2410c)

</div>

> [!IMPORTANT]
> **Hallazgo.** El grafo que https://ulissesflores.com/ publicó el **2026-12-22 (08:35 UTC)** tiene **43 nodos**: una Person
> con **20 propiedades de schema.org**, **15 enlaces `sameAs`** y **13 entradas `identifier`** (entre ellas ORCID y Lattes), además de las
> organizaciones, credenciales, universidades, ocupaciones y sitios web a los que apunta la Person. Tres campos de contacto de una
> organización quedaron fuera de la copia; el resto es el grafo tal como se publicó, y su SHA-256 está registrado en `capture.json`.

> [!WARNING]
> **Una copia fechada, no la página, y no un certificado de veracidad.** El sitio es la fuente; esta copia es de la fecha de la captura y
> puede diferir de la página publicada hoy. El repositorio comprueba la **forma** del grafo y su **identidad con la captura**. No
> comprueba que cada afirmación sea verdadera ni que cada dirección siga respondiendo.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-es-dark.svg">
  <img alt="43 nodos del grafo: persona, organizaciones, credenciales, universidades, ocupaciones y sitios web; 20 propiedades schema.org del único nodo Person; 15 enlaces sameAs de la Person a perfiles en otros lugares; 3 campos de contacto de la organización dejados fuera de esta copia" src="assets/brand/cards-es-light.svg" width="100%">
</picture>

Este repositorio no acompaña a ningún artículo. Su fuente es la página de inicio de <https://ulissesflores.com/>, cuyo primer
bloque `application/ld+json` trae un grafo schema.org: la persona, las organizaciones, las credenciales y los sitios web que la
identifican.

## Qué aporta

1. **Una copia que se puede citar y comparar.** `person.jsonld` es el grafo tal como se publicó, formateado para lectura, con la fecha de la captura y
   dos hashes en `capture.json`: uno del bloque tal como se publicó y otro de la copia.
2. **Datos de desambiguación en un solo lugar.** Los identificadores (ORCID y Lattes entre 13), los 15 enlaces `sameAs` y las propiedades de
   desambiguación del propio grafo, legibles por buscadores e índices académicos sin extraer la página.
3. **Una comprobación que corre sin conexión.** `scripts/validate.py` comprueba la forma del grafo y su identidad con la captura, y
   `tests_readme/` ata cada número de esta página al archivo del que se lee.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-es-dark.svg">
  <img alt="Nodos del grafo por tipo de schema.org: WebSite 15, EducationalOccupationalCredential 9, CollegeOrUniversity 7, Organization 6, Occupation 3, Person 1, Otros 2" src="assets/brand/chart-es-light.svg" width="100%">
</picture>

## Véalo funcionar

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/validate-dark.gif">
  <img alt="Grabación de terminal: python3 -I scripts/validate.py imprime OK y el hash del grafo; después pasan las pruebas del README" src="assets/demo/validate-light.gif" width="760">
</picture>
</p>

## De un vistazo

| | |
|---|---|
| Fuente | el primer bloque `application/ld+json` de la página de inicio de https://ulissesflores.com/ |
| Capturado | 2026-12-22, 08:35 UTC |
| Fuera de la copia | 3 campos de contacto de una organización, listados con el motivo en `capture.json` |
| Grafo | 43 nodos, uno de ellos la Person |
| Hash | SHA-256 de la forma canónica, en `capture.json` (`canonical_sha256`) |
| Código | solo la biblioteca estándar de Python 3 |
| Licencia | datos y texto CC BY 4.0, código MIT |

## Inicio rápido

```bash
git clone https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES.git
cd JSON-LD-CARLOS-ULISSES-FLORES
python3 -I scripts/validate.py
python3 -I -m unittest discover -s tests_readme
```

Salida esperada:

```text
NOTE plain http address kept as published: http://lattes.cnpq.br/6905246706890561
OK 985dcc02de2536cdcb9d76bd82c59bb05597879721066f3f1e7c5210e801965f
..............
Ran 16 tests

OK
```

La línea `NOTE` no es un fallo: el propio sitio publica esa dirección con `http` simple, y la copia la conserva tal como se
publicó.

## Resultados

**Qué contiene el grafo.** Los 43 nodos por tipo de schema.org
([`capture.json`](capture.json) y [`person.jsonld`](person.jsonld) son las únicas entradas):

| Tipo | Nodos | Qué son |
|---|---:|---|
| `WebSite` | 15 | la página de inicio y los demás sitios web de la Person |
| `EducationalOccupationalCredential` | 9 | títulos, cursos de extensión, unas prácticas y credenciales digitales |
| `CollegeOrUniversity` | 7 | las instituciones detrás de las credenciales |
| `Organization` | 6 | organizaciones a las que la Person pertenece o para las que trabaja |
| `Occupation` | 3 | ocupaciones de la Person |
| `Person` | 1 | la persona de la que trata el sitio |
| Otros | 2 | una organización gubernamental y un servicio profesional |

**A dónde apunta la Person.** Toda referencia `@id` de la Person se resuelve en un nodo del grafo (una prueba lo comprueba).

| Propiedad | Entradas | Apunta a |
|---|---:|---|
| `sameAs` | 15 | perfiles y páginas en otros lugares |
| `identifier` | 13 | identificadores tipados, entre ellos ORCID y Lattes |
| `hasCredential` | 9 | nodos de credencial |
| `alumniOf` | 7 | nodos de universidad |
| `memberOf` | 6 | nodos de organización |
| `affiliation` | 6 | nodos de organización |
| `hasOccupation` | 3 | nodos de ocupación |
| `knowsAbout` | 21 | temas, como texto simple |

El grafo no declara ningún DOI ni lista de publicaciones: identifica a la persona, no cataloga obras.

## Qué se afirma y qué no

| Afirmado (y probado) | No afirmado |
|---|---|
| El archivo se lee sin error, su contexto es schema.org, exactamente una `Person` lleva el ORCID 0000-0002-6034-7765 y ningún `@id` se repite | Que alguna afirmación del grafo sea verdadera: títulos, fechas, credenciales, afiliaciones |
| `person.jsonld` es el grafo que `capture.json` registra, por el SHA-256 de la forma canónica | Que la copia sea igual a la página publicada hoy: el sitio es la fuente de la verdad |
| Los 3 campos de contacto dejados fuera no están en la copia y están listados con el motivo | Que las direcciones del grafo respondan: el repositorio no las consulta |
| Los números de esta página se leen del archivo con `assets/brand/make_brand.py` y los ata `tests_readme/` | Que un recuento mida importancia: es el recuento de lo que el archivo declara |

## Integridad

No hay sello del árbol ni sello de tiempo de terceros: el repositorio es pequeño, y la comprobación son los dos hashes de `capture.json`.

```bash
python3 -I scripts/validate.py       # recalcula el hash de person.jsonld y lo compara con capture.json
python3 -I -m unittest discover -s tests_readme   # números, figuras, cinco README, estructura del grafo
```

- `canonical_sha256` es el SHA-256 de `person.jsonld` en forma canónica (`json.dumps` con claves ordenadas, sin espacios, UTF-8).
- `published_canonical_sha256` es el mismo hash del bloque tal como la página lo publicó, antes de retirar los tres campos.
- Si el sitio cambia, la copia se sustituye por una nueva captura (`python3 scripts/validate.py --record <marca UTC>`), no se edita.

## Estructura

```text
person.jsonld          el grafo, formateado, sin los 3 campos listados en capture.json
capture.json           fuente, fecha de la captura, campos omitidos y el motivo, los dos hashes
scripts/validate.py    la comprobación que corre en CI
tests_readme/          ata los números de esta página, las figuras, los cinco README y el grafo
assets/brand/          banner, tarjetas de hallazgos y gráfico dibujados por código desde person.jsonld; marca del laboratorio
assets/demo/           grabación de terminal de la comprobación
docs/adr/              decisiones
docs/community/        guía de contribución y código de conducta en otros cuatro idiomas
.github/               CI, CodeQL, Scorecard, Dependabot, formularios de issues y de pull requests
```

## Cómo contribuir

Una corrección de hecho (con su fuente), un enlace que ya no funciona o un identificador que falta: abra un issue. La guía está en
[CONTRIBUTING.md](CONTRIBUTING.md), en inglés, [português](docs/community/CONTRIBUTING.pt-BR.md), [español](docs/community/CONTRIBUTING.es.md),
[italiano](docs/community/CONTRIBUTING.it.md) y [עברית](docs/community/CONTRIBUTING.he.md). El código de conducta es
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Las vulnerabilidades van por el reporte privado de [SECURITY.md](SECURITY.md).

## Autoría

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Cómo citar

Hasta que se emita un DOI, cite el repositorio y el hash de la captura:

```bibtex
@dataset{flores_jsonld_identity_record,
  author  = {Flores, Carlos Ulisses},
  title   = {JSON-LD identity record of Carlos Ulisses Flores},
  year    = {2026},
  version = {0.1.0},
  url     = {https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES}
}
```

Metadatos legibles por máquina: [`CITATION.cff`](CITATION.cff) (GitHub muestra el botón "Cite this repository"),
[`codemeta.json`](codemeta.json) y [`.zenodo.json`](.zenodo.json). La captura se identifica por el hash de `capture.json`.

## Licencia

Datos y texto: [CC BY 4.0](LICENSE). Código (`scripts/`, `assets/brand/make_brand.py`, `tests_readme/`): MIT, como dice el encabezado
de cada archivo. La marca del Codex Hash Research Laboratory (`assets/brand/lab-lockup-*.png`) no está cubierta por ninguna de las dos licencias;
véase el [`NOTICE`](NOTICE).

## Referencias de anclaje

- schema.org, `Person`: <https://schema.org/Person>
- JSON-LD 1.1, Recomendación del W3C (2020): <https://www.w3.org/TR/json-ld11/>
- Registro ORCID de Carlos Ulisses Flores: <https://orcid.org/0000-0002-6034-7765>
