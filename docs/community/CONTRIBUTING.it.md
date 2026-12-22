<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Come contribuire

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md) · **Italiano** · [עברית](CONTRIBUTING.he.md)

Grazie per aver dato un'occhiata. Questo repository conserva una copia datata dei dati strutturati (JSON-LD) che https://ulissesflores.com/ pubblica sul suo autore, e uno script che verifica la copia.

## La verifica

```bash
python3 -I scripts/validate.py
```

Deve stampare `OK`: il grafo si legge senza errori, il contesto è schema.org, c'è esattamente una `Person` con l'ORCID dell'autore, ogni `@id` è unico e il grafo è quello registrato in `capture.json`. Il lint è `ruff format --check . && ruff check .`.

## Regole

1. **`person.jsonld` è una copia di ciò che pubblica il sito.** Non modificarlo mai a mano; i tre campi di contatto che `capture.json` elenca in `omitted` restano fuori. Per cambiare un dato, cambia il sito, cattura di nuovo il primo blocco `application/ld+json` della pagina iniziale, sostituisci il file ed esegui `python3 -I scripts/validate.py --record <utc-time>`. Una funzionalità nuova (uno script, un controllo, una tabella) arriva con un test in `tests_readme/` (`python3 -I -m unittest discover -s tests_readme`), aggiunto nella stessa pull request; la CI esegue la suite a ogni pull request.
2. **Nessun dato privato.** Solo ciò che il sito mostra già pubblicamente; nessun percorso personale, token o indirizzo e-mail privato.

## Benvenuti

Una correzione di fatto (indica la fonte del dato), un link che non funziona più, un identificatore o una lingua mancante, o un errore della verifica su una copia non modificata: apri una issue pubblica.

## Sicurezza

Segnala le vulnerabilità in privato tramite la segnalazione privata delle vulnerabilità di GitHub; vedi `SECURITY.md`.

La partecipazione è regolata dal [Codice di Condotta](../../CODE_OF_CONDUCT.md).
