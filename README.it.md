<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-it-dark.svg">
  <img alt="JSON-LD-CARLOS-ULISSES-FLORES: Il grafo che ulissesflores.com pubblica su Carlos Ulisses Flores: 43 nodi, una Person con 15 link sameAs; copiato il 2026-12-23 e controllato da uno script." src="assets/brand/banner-it-light.svg" width="100%">
</picture>

**I dati strutturati che ulissesflores.com pubblica su Carlos Ulisses Flores, conservati in una copia datata che uno script può controllare: 43 nodi, una Person, 15 link `sameAs`.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

[![CI](https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES/actions/workflows/ci.yml)
![dati e testo: CC BY 4.0](https://img.shields.io/badge/data%20%26%20text-CC--BY--4.0-0f766e)
![codice: MIT](https://img.shields.io/badge/code-MIT-0f766e)
![Python 3.12](https://img.shields.io/badge/python-3.12-0f766e)
![catturato il 2026-12-23](https://img.shields.io/badge/captured-2026--12--23-c2410c)

</div>

> [!IMPORTANT]
> **Risultato.** Il grafo che https://ulissesflores.com/ ha pubblicato il **2026-12-23 (11:50 UTC)** ha **43 nodi** (le voci di primo
> livello di `@graph`): una Person con **15 link `sameAs`** e **13 voci `identifier`** (tra cui ORCID e Lattes),
> organizzazioni (tra cui un ente pubblico), credenziali, università, occupazioni, un servizio professionale e i nodi di sito web.
> Tre campi di contatto di un'organizzazione sono stati lasciati fuori dalla copia; il resto è il grafo come la pagina lo ha
> pubblicato, e lo SHA-256 della copia è registrato in `capture.json`.

> [!WARNING]
> **Una copia datata, non la pagina originale né un certificato di veridicità.** Il sito è la fonte; questa copia rispecchia il contenuto al momento della cattura e
> può differire dalla pagina online oggi. Il repository controlla la **forma** del grafo e che il grafo sia **identico a quello catturato**. Non
> controlla che ogni affermazione sia vera né che ogni indirizzo risponda ancora.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-it-dark.svg">
  <img alt="43 nodi di primo livello nel grafo, uno dei quali la Person; 20 proprietà dell'unico nodo Person (le parole chiave @id e @type non contano); 15 link sameAs dalla Person a profili e pagine; 3 campi di contatto di un'organizzazione fuori da questa copia" src="assets/brand/cards-it-light.svg" width="100%">
</picture>

Questo repository non accompagna alcun articolo. La sua fonte è la pagina iniziale di <https://ulissesflores.com/>, il cui primo
blocco `application/ld+json` contiene un grafo schema.org: la persona, e le organizzazioni, le credenziali, le occupazioni e i siti web
descritti attorno a essa.

## Che cosa apporta

1. **Una copia che si può citare e confrontare.** `person.jsonld` è il grafo come è stato catturato, formattato per la lettura, con la data della cattura e
   due hash in `capture.json`: uno del blocco come è stato pubblicato e uno della copia.
2. **Dati di disambiguazione in un solo posto.** Gli identificatori (13 voci, tra cui ORCID e Lattes), i 15 link `sameAs` e le proprietà di
   disambiguazione del grafo stesso, disponibili ai programmi senza dover estrarre i dati dalla pagina web.
3. **Un controllo che si esegue offline.** `scripts/validate.py` controlla la forma del grafo e che il grafo sia identico a quello catturato, e
   `tests_readme/` confronta con il file l'apertura, il Risultato, i conteggi delle tabelle e le figure.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-it-dark.svg">
  <img alt="Nodi di primo livello del grafo, per tipo di schema.org: WebSite 15; EducationalOccupationalCredential 9; CollegeOrUniversity 7; Organization 6; Occupation 3; Person 1; Altri 2" src="assets/brand/chart-it-light.svg" width="100%">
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
| Catturato | 2026-12-23, 11:50 UTC |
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
OK 1b47c4136e33447a49e86ee3aa2880c03ca2157eadcae45fb280c8ba6a6bb0ff
.....................
----------------------------------------------------------------------
Ran 21 tests in 0.02s

OK
```

La riga `NOTE` non è un errore: il sito stesso pubblica quell'indirizzo con `http` non cifrato, e la copia lo conserva come è stato
pubblicato.

## Risultati

**Che cosa contiene il grafo.** I 43 nodi di primo livello per tipo di schema.org
([`capture.json`](capture.json) e [`person.jsonld`](person.jsonld) sono gli unici input):

| Tipo | Nodi | Che cosa sono |
|---|---:|---|
| `WebSite` | 15 | record di sito web: la pagina iniziale (elencata due volte) e gli altri siti citati nel grafo |
| `EducationalOccupationalCredential` | 9 | titoli e programmi di studio (uno in corso), corsi di estensione universitaria, un tirocinio e credenziali digitali |
| `CollegeOrUniversity` | 7 | le istituzioni dietro le credenziali |
| `Organization` | 6 | record di tipo `Organization` |
| `Occupation` | 3 | occupazioni della Person |
| `Person` | 1 | la persona di cui tratta il sito |
| Altri | 2 | un'organizzazione governativa e un servizio professionale |

**Dove rimanda la Person.** Ogni riferimento `@id` della Person si risolve in un nodo del grafo (un test lo controlla).

| Proprietà | Voci | Rimanda a |
|---|---:|---|
| `sameAs` | 15 | profili e pagine, tra cui la pagina iniziale |
| `identifier` | 13 | identificatori (tra cui ORCID e Lattes) e punteggi |
| `hasCredential` | 9 | nodi di credenziale |
| `alumniOf` | 7 | nodi di università |
| `memberOf` | 6 | nodi di organizzazione |
| `affiliation` | 6 | nodi di organizzazione |
| `hasOccupation` | 3 | nodi di occupazione |
| `knowsAbout` | 21 | argomenti in formato testo semplice |

Il grafo non dichiara alcun DOI né un elenco di pubblicazioni: identifica la persona, non cataloga opere.

## Che cosa si afferma e che cosa no

| Affermato (e testato) | Non affermato |
|---|---|
| Il file viene analizzato senza errori, il suo contesto è schema.org, esattamente una `Person` contiene l'identificatore ORCID 0000-0002-6034-7765 e nessuna coppia di nodi di primo livello condivide un `@id` | Che un'affermazione del grafo sia vera: titoli, date, credenziali, affiliazioni |
| `person.jsonld` è il grafo che `capture.json` registra, per SHA-256 della forma canonica | Che la copia sia uguale alla pagina online oggi: il sito è la fonte di verità |
| I 3 campi di contatto omessi non sono nella copia e sono elencati con il motivo | Che gli indirizzi del grafo rispondano: il repository non li interroga |
| I numeri dell'apertura e del Risultato, i conteggi delle due tabelle e i testi delle figure sono letti dal file e controllati da `tests_readme/` | Che tutte le proprietà siano termini validi di schema.org: il vocabolario non è validato |

## Integrità

Non c'è un sigillo di integrità dell'albero dei file né una marca temporale di terzi: il repository è piccolo, e il controllo offline si basa sull'hash della copia registrato in `capture.json`.

```bash
python3 -I scripts/validate.py       # ricalcola l'hash di person.jsonld e lo confronta con capture.json
python3 -I -m unittest discover -s tests_readme   # numeri, figure, cinque README, struttura del grafo
```

- `canonical_sha256` è lo SHA-256 di `person.jsonld` in forma canonica (`json.dumps` con chiavi ordinate, separatori compatti e `ensure_ascii=False`, codificato in UTF-8); il validatore lo ricalcola. È la convenzione di questo repository, non una canonicalizzazione standard dei grafi JSON-LD.
- `published_canonical_sha256` è lo stesso hash del blocco come la pagina lo ha pubblicato alla cattura, prima di togliere i tre campi. È registrato, non verificato offline: il blocco originale non è nel repository.
- Se il sito cambia, la copia è sostituita da una nuova cattura: `person.jsonld` e `capture.json` si aggiornano insieme, e `python3 scripts/validate.py --record <marca temporale UTC>` riscrive la data della cattura e l'hash della copia (non i campi omessi né l'hash del blocco pubblicato).

## Struttura

```text
person.jsonld          il grafo, formattato, senza i 3 campi elencati in capture.json
capture.json           fonte, data della cattura, campi omessi e il motivo, i due hash
scripts/validate.py    il controllo eseguito in CI
tests_readme/          controlla l'apertura, il Risultato, i conteggi delle tabelle, le figure e il grafo
assets/brand/          banner, schede dei risultati e grafico disegnati dal codice a partire da person.jsonld; marchio del laboratorio
assets/demo/           registrazione dell'esecuzione del controllo nel terminale
docs/adr/              decisioni
docs/community/        guida al contributo e codice di condotta in altre quattro lingue
.github/               CI, CodeQL, Scorecard, Dependabot, moduli per issue e pull request
```

## Come contribuire

Una correzione di un errore fattuale (con la sua fonte), un link che non funziona più o un identificatore mancante: apri un'issue. La guida è in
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
[![Sito web](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Come citare

Finché non sarà emesso un DOI, cita il repository, la versione e la cattura (data e hash sono in `capture.json`):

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

Metadati leggibili dalla macchina: [`CITATION.cff`](CITATION.cff) (GitHub mostra il pulsante "Cite this repository"),
[`codemeta.json`](codemeta.json) e [`.zenodo.json`](.zenodo.json). La cattura si identifica con l'hash in `capture.json`.

## Licenza

Dati e testo: [CC BY 4.0](LICENSE). Codice (`scripts/`, `assets/brand/make_brand.py`, `tests_readme/`): [MIT](LICENSES/MIT.txt), come dice l'intestazione
di ogni file. Il marchio del Codex Hash Research Laboratory (`assets/brand/lab-lockup-*.png`) non è coperto da nessuna delle due licenze;
si veda il [`NOTICE`](NOTICE).

## Riferimenti di ancoraggio

- schema.org, `Person`: <https://schema.org/Person>
- JSON-LD 1.1, Raccomandazione del W3C (2020): <https://www.w3.org/TR/json-ld11/>
- Record ORCID di Carlos Ulisses Flores: <https://orcid.org/0000-0002-6034-7765>
