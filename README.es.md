<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-es-dark.svg">
  <img alt="JSON-LD-CARLOS-ULISSES-FLORES: El grafo que ulissesflores.com publica sobre su autor: 43 nodos, una Person con 15 enlaces sameAs; copiado el 2026-12-23 y comprobado por script." src="assets/brand/banner-es-light.svg" width="100%">
</picture>

**Los datos estructurados que ulissesflores.com publica sobre Carlos Ulisses Flores, guardados en una copia fechada que un script puede comprobar: 43 nodos, una Person, 15 enlaces `sameAs`.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

[![CI](https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES/actions/workflows/ci.yml)
![datos y texto: CC BY 4.0](https://img.shields.io/badge/data%20%26%20text-CC--BY--4.0-0f766e)
![código: MIT](https://img.shields.io/badge/code-MIT-0f766e)
![Python 3.12](https://img.shields.io/badge/python-3.12-0f766e)
![capturado el 2026-12-23](https://img.shields.io/badge/captured-2026--12--23-c2410c)

</div>

> [!IMPORTANT]
> **Hallazgo.** El grafo que https://ulissesflores.com/ publicó el **2026-12-23 (11:50 UTC)** tiene **43 nodos** (las entradas de primer
> nivel de `@graph`): una Person con **15 enlaces `sameAs`** y **13 entradas `identifier`** (entre ellas ORCID y Lattes),
> organizaciones (entre ellas un organismo público), credenciales, universidades, ocupaciones, un servicio profesional y los nodos de sitio web.
> Tres campos de contacto de una organización quedaron fuera de la copia; el resto es el grafo tal como lo publicó la página, y el
> SHA-256 de la copia está registrado en `capture.json`.

> [!WARNING]
> **Una copia fechada, no la página original ni un certificado de veracidad.** El sitio es la fuente; esta copia refleja el contenido en el momento de la captura y
> puede diferir de la versión actual de la página. El repositorio comprueba la **forma** del grafo y que el grafo sea **idéntico al que se capturó**. No
> comprueba que cada afirmación sea verdadera ni que cada dirección siga respondiendo.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-es-dark.svg">
  <img alt="43 nodos de primer nivel en el grafo, uno de ellos la Person; 20 propiedades del único nodo Person (las palabras clave @id y @type no cuentan); 15 enlaces sameAs de la Person a perfiles y páginas; 3 campos de contacto de una organización fuera de esta copia" src="assets/brand/cards-es-light.svg" width="100%">
</picture>

Este repositorio no acompaña a ningún artículo. Su fuente es la página de inicio de <https://ulissesflores.com/>, cuyo primer
bloque `application/ld+json` trae un grafo schema.org: la persona, y las organizaciones, credenciales, ocupaciones y sitios web
descritos en torno a ella.

## Qué aporta

1. **Una copia que se puede citar y comparar.** `person.jsonld` es el grafo tal como se capturó, formateado para lectura, con la fecha de la captura y
   dos hashes en `capture.json`: uno del bloque tal como se publicó y otro de la copia.
2. **Datos de desambiguación en un solo lugar.** Los identificadores (13 entradas, entre ellas ORCID y Lattes), los 15 enlaces `sameAs` y las propiedades de
   desambiguación del propio grafo, disponibles para programas sin necesidad de extraer datos de la página web.
3. **Una comprobación que se ejecuta sin conexión.** `scripts/validate.py` comprueba la forma del grafo y que el grafo sea idéntico al que se capturó, y
   `tests_readme/` contrasta con el archivo la apertura, el Hallazgo, los recuentos de las tablas y las figuras.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-es-dark.svg">
  <img alt="Nodos de primer nivel del grafo, por tipo de schema.org: WebSite 15; EducationalOccupationalCredential 9; CollegeOrUniversity 7; Organization 6; Occupation 3; Person 1; Otros 2" src="assets/brand/chart-es-light.svg" width="100%">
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
| Capturado | 2026-12-23, 11:50 UTC |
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
OK 1b47c4136e33447a49e86ee3aa2880c03ca2157eadcae45fb280c8ba6a6bb0ff
.....................
----------------------------------------------------------------------
Ran 21 tests in 0.02s

OK
```

La línea `NOTE` no es un fallo: el propio sitio publica esa dirección con `http` sin cifrar, y la copia la conserva tal como se
publicó.

## Resultados

**Qué contiene el grafo.** Los 43 nodos de primer nivel por tipo de schema.org
([`capture.json`](capture.json) y [`person.jsonld`](person.jsonld) son las únicas entradas):

| Tipo | Nodos | Qué son |
|---|---:|---|
| `WebSite` | 15 | registros de sitio web: la página de inicio (listada dos veces) y los demás sitios citados en el grafo |
| `EducationalOccupationalCredential` | 9 | títulos y programas (uno en curso), cursos de extensión, unas prácticas y credenciales digitales |
| `CollegeOrUniversity` | 7 | las instituciones detrás de las credenciales |
| `Organization` | 6 | registros del tipo `Organization` |
| `Occupation` | 3 | ocupaciones de la Person |
| `Person` | 1 | la persona de la que trata el sitio |
| Otros | 2 | una organización gubernamental y un servicio profesional |

**A dónde apunta la Person.** Toda referencia `@id` de la Person se resuelve en un nodo del grafo (una prueba lo comprueba).

| Propiedad | Entradas | Apunta a |
|---|---:|---|
| `sameAs` | 15 | perfiles y páginas, entre ellos la página de inicio |
| `identifier` | 13 | identificadores (entre ellos ORCID y Lattes) y puntuaciones |
| `hasCredential` | 9 | nodos de credencial |
| `alumniOf` | 7 | nodos de universidad |
| `memberOf` | 6 | nodos de organización |
| `affiliation` | 6 | nodos de organización |
| `hasOccupation` | 3 | nodos de ocupación |
| `knowsAbout` | 21 | temas en texto plano |

El grafo no declara ningún DOI ni lista de publicaciones: identifica a la persona, no cataloga obras.

## Qué se afirma y qué no

| Afirmado (y probado) | No afirmado |
|---|---|
| El archivo se analiza sin errores, su contexto es schema.org, exactamente una `Person` contiene el identificador ORCID 0000-0002-6034-7765 y ningún par de nodos de primer nivel comparte un `@id` | Que alguna afirmación del grafo sea verdadera: títulos, fechas, credenciales, afiliaciones |
| `person.jsonld` es el grafo que `capture.json` registra, por el SHA-256 de la forma canónica | Que la copia sea igual a la versión actual de la página: el sitio es la fuente de la verdad |
| Los 3 campos de contacto omitidos no están en la copia y están listados con el motivo | Que las direcciones del grafo respondan: el repositorio no las consulta |
| Los números de la apertura y del Hallazgo, los recuentos de las dos tablas y los textos de las figuras se leen del archivo y los comprueba `tests_readme/` | Que todas las propiedades sean términos válidos de schema.org: el vocabulario no se valida |

## Integridad

No hay sello de integridad del árbol de archivos ni sello de tiempo de terceros: el repositorio es pequeño, y la comprobación sin conexión se basa en el hash de la copia registrado en `capture.json`.

```bash
python3 -I scripts/validate.py       # recalcula el hash de person.jsonld y lo compara con capture.json
python3 -I -m unittest discover -s tests_readme   # números, figuras, cinco README, estructura del grafo
```

- `canonical_sha256` es el SHA-256 de `person.jsonld` en forma canónica (`json.dumps` con claves ordenadas, separadores compactos y `ensure_ascii=False`, codificado en UTF-8); el validador lo recalcula. Es la convención de este repositorio, no una canonicalización estándar de grafos JSON-LD.
- `published_canonical_sha256` es el mismo hash del bloque tal como la página lo publicó en la captura, antes de retirar los tres campos. Está registrado, no verificado sin conexión: el bloque original no está en el repositorio.
- Si el sitio cambia, la copia se sustituye por una nueva captura: `person.jsonld` y `capture.json` se actualizan juntos, y `python3 scripts/validate.py --record <marca de tiempo UTC>` reescribe la fecha de la captura y el hash de la copia (no los campos omitidos ni el hash del bloque publicado).

## Estructura

```text
person.jsonld          el grafo, formateado, sin los 3 campos listados en capture.json
capture.json           fuente, fecha de la captura, campos omitidos y el motivo, los dos hashes
scripts/validate.py    la comprobación que se ejecuta en CI
tests_readme/          comprueba la apertura, el Hallazgo, los recuentos de las tablas, las figuras y el grafo
assets/brand/          banner, tarjetas de hallazgos y gráfico dibujados por código desde person.jsonld; marca del laboratorio
assets/demo/           grabación de la ejecución de la comprobación en la terminal
docs/adr/              decisiones
docs/community/        guía de contribución y código de conducta en otros cuatro idiomas
.github/               CI, CodeQL, Scorecard, Dependabot, formularios de issues y de pull requests
```

## Cómo contribuir

Una corrección de un error factual (con su fuente), un enlace que ya no funciona o un identificador que falta: abra un issue. La guía está en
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
[![Sitio web](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Cómo citar

Hasta que se emita un DOI, cite el repositorio, la versión y la captura (su fecha y su hash están en `capture.json`):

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

Metadatos legibles por máquina: [`CITATION.cff`](CITATION.cff) (GitHub muestra el botón "Cite this repository"),
[`codemeta.json`](codemeta.json) y [`.zenodo.json`](.zenodo.json). La captura se identifica por el hash de `capture.json`.

## Licencia

Datos y texto: [CC BY 4.0](LICENSE). Código (`scripts/`, `assets/brand/make_brand.py`, `tests_readme/`): [MIT](LICENSES/MIT.txt), como dice el encabezado
de cada archivo. La marca del Codex Hash Research Laboratory (`assets/brand/lab-lockup-*.png`) no está cubierta por ninguna de las dos licencias;
véase el [`NOTICE`](NOTICE).

## Referencias de anclaje

- schema.org, `Person`: <https://schema.org/Person>
- JSON-LD 1.1, Recomendación del W3C (2020): <https://www.w3.org/TR/json-ld11/>
- Registro ORCID de Carlos Ulisses Flores: <https://orcid.org/0000-0002-6034-7765>
