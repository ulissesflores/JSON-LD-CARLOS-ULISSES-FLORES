<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-it-dark.svg">
  <img alt="JSON-LD-CARLOS-ULISSES-FLORES: il grafo che ulissesflores.com pubblica su Carlos Ulisses Flores ha 43 nodi, una Person con 15 link sameAs; copiato il 2026-12-22 e controllato da uno script." src="assets/brand/banner-it-light.svg" width="100%">
</picture>

**I dati strutturati che ulissesflores.com pubblica su Carlos Ulisses Flores, conservati in una copia datata che uno script può controllare: 43 nodi, una Person, 15 link `sameAs`.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

[![CI](https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES/actions/workflows/ci.yml)
![dati e testo: CC BY 4.0](https://img.shields.io/badge/data%20%26%20text-CC--BY--4.0-0f766e)
![codice: MIT](https://img.shields.io/badge/code-MIT-0f766e)
![Python 3.12](https://img.shields.io/badge/python-3.12-0f766e)
![catturato il 2026-12-22](https://img.shields.io/badge/captured-2026--12--22-c2410c)

</div>

> [!IMPORTANT]
> **Risultato.** Il grafo che https://ulissesflores.com/ ha pubblicato il **2026-12-22 (08:35 UTC)** ha **43 nodi**: una Person
> con **20 proprietà di schema.org**, **15 link `sameAs`** e **13 voci `identifier`** (tra cui ORCID e Lattes), più le
> organizzazioni, le credenziali, le università, le occupazioni e i siti web a cui la Person rimanda. Tre campi di contatto di un'organizzazione
> sono stati lasciati fuori dalla copia; il resto è il grafo come è stato pubblicato, e il suo SHA-256 è registrato in `capture.json`.

> [!WARNING]
> **Una copia datata, non la pagina, e non un certificato di veridicità.** Il sito è la fonte; questa copia è della data della cattura e
> può differire dalla pagina online oggi. Il repository controlla la **forma** del grafo e la sua **identità con la cattura**. Non
> controlla che ogni affermazione sia vera né che ogni indirizzo risponda ancora.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-it-dark.svg">
  <img alt="43 nodi nel grafo: persona, organizzazioni, credenziali, università, occupazioni e siti web; 20 proprietà schema.org dell'unico nodo Person; 15 link sameAs dalla Person a profili altrove; 3 campi di contatto dell'organizzazione lasciati fuori da questa copia" src="assets/brand/cards-it-light.svg" width="100%">
</picture>

Questo repository non accompagna alcun articolo. La sua fonte è la pagina iniziale di <https://ulissesflores.com/>, il cui primo
blocco `application/ld+json` contiene un grafo schema.org: la persona, le organizzazioni, le credenziali e i siti web che la
identificano.

## Che cosa apporta

1. **Una copia che si può citare e confrontare.** `person.jsonld` è il grafo come è stato pubblicato, formattato per la lettura, con la data della cattura e
   due hash in `capture.json`: uno del blocco come è stato pubblicato e uno della copia.
2. **Dati di disambiguazione in un solo posto.** Gli identificatori (ORCID e Lattes tra 13), i 15 link `sameAs` e le proprietà di
   disambiguazione del grafo stesso, leggibili da motori di ricerca e indici accademici senza estrarre la pagina.
3. **Un controllo che funziona offline.** `scripts/validate.py` controlla la forma del grafo e la sua identità con la cattura, e
   `tests_readme/` vincola ogni numero di questa pagina al file da cui è letto.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-it-dark.svg">
  <img alt="Nodi del grafo per tipo di schema.org: WebSite 15, EducationalOccupationalCredential 9, CollegeOrUniversity 7, Organization 6, Occupation 3, Person 1, Altri 2" src="assets/brand/chart-it-light.svg" width="100%">
</picture>

## Guardalo in azione

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/validate-dark.gif">
  <img alt="Registrazione del terminale: python3 -I scripts/validate.py stampa OK e l'hash del grafo; poi i test del README passano" src="assets/demo/validate-light.gif" width="760">
</picture>
</p>

## In breve

| | |
|---|---|
| Fonte | il primo blocco `application/ld+json` della pagina iniziale di https://ulissesflores.com/ |
| Catturato | 2026-12-22, 08:35 UTC |
| Fuori dalla copia | 3 campi di contatto di un'organizzazione, elencati con il motivo in `capture.json` |
| Grafo | 43 nodi, uno dei quali la Person |
| Hash | SHA-256 della forma canonica, in `capture.json` (`canonical_sha256`) |
| Codice | solo la libreria standard di Python 3 |
| Licenza | dati e testo CC BY 4.0, codice MIT |

## Avvio rapido

```bash
git clone https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES.git
cd JSON-LD-CARLOS-ULISSES-FLORES
python3 -I scripts/validate.py
python3 -I -m unittest discover -s tests_readme
```

Output atteso:

```text
NOTE plain http address kept as published: http://lattes.cnpq.br/6905246706890561
OK 985dcc02de2536cdcb9d76bd82c59bb05597879721066f3f1e7c5210e801965f
..............
Ran 16 tests in 0.02s

OK
```

La riga `NOTE` non è un errore: il sito stesso pubblica quell'indirizzo con `http` semplice, e la copia lo conserva come è stato
pubblicato.

## Risultati

**Che cosa contiene il grafo.** I 43 nodi per tipo di schema.org
([`capture.json`](capture.json) e [`person.jsonld`](person.jsonld) sono gli unici input):

| Tipo | Nodi | Che cosa sono |
|---|---:|---|
| `WebSite` | 15 | la pagina iniziale e gli altri siti web della Person |
| `EducationalOccupationalCredential` | 9 | titoli di studio, corsi di extension, un tirocinio e credenziali digitali |
| `CollegeOrUniversity` | 7 | le istituzioni dietro le credenziali |
| `Organization` | 6 | organizzazioni a cui la Person appartiene o per cui lavora |
| `Occupation` | 3 | occupazioni della Person |
| `Person` | 1 | la persona di cui tratta il sito |
| Altri | 2 | un'organizzazione governativa e un servizio professionale |

**Dove rimanda la Person.** Ogni riferimento `@id` della Person si risolve in un nodo del grafo (un test lo controlla).

| Proprietà | Voci | Rimanda a |
|---|---:|---|
| `sameAs` | 15 | profili e pagine altrove |
| `identifier` | 13 | identificatori tipizzati, tra cui ORCID e Lattes |
| `hasCredential` | 9 | nodi di credenziale |
| `alumniOf` | 7 | nodi di università |
| `memberOf` | 6 | nodi di organizzazione |
| `affiliation` | 6 | nodi di organizzazione |
| `hasOccupation` | 3 | nodi di occupazione |
| `knowsAbout` | 21 | argomenti, come testo semplice |

Il grafo non dichiara alcun DOI né un elenco di pubblicazioni: identifica la persona, non cataloga opere.

## Che cosa si afferma e che cosa no

| Affermato (e testato) | Non affermato |
|---|---|
| Il file si legge senza errori, il suo contesto è schema.org, esattamente una `Person` porta l'ORCID 0000-0002-6034-7765 e nessun `@id` si ripete | Che un'affermazione del grafo sia vera: titoli, date, credenziali, affiliazioni |
| `person.jsonld` è il grafo che `capture.json` registra, per SHA-256 della forma canonica | Che la copia sia uguale alla pagina online oggi: il sito è la fonte di verità |
| I 3 campi di contatto lasciati fuori non sono nella copia e sono elencati con il motivo | Che gli indirizzi del grafo rispondano: il repository non li interroga |
| I numeri di questa pagina sono letti dal file da `assets/brand/make_brand.py` e vincolati da `tests_readme/` | Che un conteggio misuri l'importanza: è il conteggio di ciò che il file dichiara |

## Integrità

Non c'è sigillo dell'albero né marca temporale di terzi: il repository è piccolo, e il controllo sono i due hash di `capture.json`.

```bash
python3 -I scripts/validate.py       # ricalcola l'hash di person.jsonld e lo confronta con capture.json
python3 -I -m unittest discover -s tests_readme   # numeri, figure, cinque README, struttura del grafo
```

- `canonical_sha256` è lo SHA-256 di `person.jsonld` in forma canonica (`json.dumps` con chiavi ordinate, senza spazi, UTF-8).
- `published_canonical_sha256` è lo stesso hash del blocco come la pagina lo ha pubblicato, prima di togliere i tre campi.
- Se il sito cambia, la copia è sostituita da una nuova cattura (`python3 scripts/validate.py --record <marca UTC>`), non modificata.

## Struttura

```text
person.jsonld          il grafo, formattato, senza i 3 campi elencati in capture.json
capture.json           fonte, data della cattura, campi omessi e il motivo, i due hash
scripts/validate.py    il controllo che gira in CI
tests_readme/          vincola i numeri di questa pagina, le figure, i cinque README e il grafo
assets/brand/          banner, schede dei risultati e grafico disegnati dal codice a partire da person.jsonld; marchio del laboratorio
assets/demo/           registrazione del terminale del controllo
docs/adr/              decisioni
docs/community/        guida al contributo e codice di condotta in altre quattro lingue
.github/               CI, CodeQL, Scorecard, Dependabot, moduli per issue e pull request
```

## Come contribuire

Una correzione di fatto (con la sua fonte), un link che non funziona più o un identificatore mancante: apri una issue. La guida è in
[CONTRIBUTING.md](CONTRIBUTING.md), in inglese, [português](docs/community/CONTRIBUTING.pt-BR.md), [español](docs/community/CONTRIBUTING.es.md),
[italiano](docs/community/CONTRIBUTING.it.md) e [עברית](docs/community/CONTRIBUTING.he.md). Il codice di condotta è
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Le vulnerabilità passano per la segnalazione privata in [SECURITY.md](SECURITY.md).

## Paternità

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Come citare

Finché non sarà emesso un DOI, citare il repository e l'hash della cattura:

```bibtex
@dataset{flores_jsonld_identity_record,
  author  = {Flores, Carlos Ulisses},
  title   = {JSON-LD identity record of Carlos Ulisses Flores},
  year    = {2026},
  version = {0.1.0},
  url     = {https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES}
}
```

Metadati leggibili dalla macchina: [`CITATION.cff`](CITATION.cff) (GitHub mostra il pulsante "Cite this repository"),
[`codemeta.json`](codemeta.json) e [`.zenodo.json`](.zenodo.json). La cattura si identifica con l'hash in `capture.json`.

## Licenza

Dati e testo: [CC BY 4.0](LICENSE). Codice (`scripts/`, `assets/brand/make_brand.py`, `tests_readme/`): MIT, come dice l'intestazione
di ogni file. Il marchio del Codex Hash Research Laboratory (`assets/brand/lab-lockup-*.png`) non è coperto da nessuna delle due licenze;
si veda il [`NOTICE`](NOTICE).

## Riferimenti di ancoraggio

- schema.org, `Person`: <https://schema.org/Person>
- JSON-LD 1.1, Raccomandazione del W3C (2020): <https://www.w3.org/TR/json-ld11/>
- Record ORCID di Carlos Ulisses Flores: <https://orcid.org/0000-0002-6034-7765>
