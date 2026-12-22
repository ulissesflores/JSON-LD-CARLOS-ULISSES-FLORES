<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Como contribuir

[English](../../CONTRIBUTING.md) · **Português (Brasil)** · [Español](CONTRIBUTING.es.md) · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Obrigado por dar uma olhada. Este repositório guarda uma cópia datada dos dados estruturados (JSON-LD) que https://ulissesflores.com/ publica sobre o autor, e um script que confere a cópia.

## A verificação

```bash
python3 -I scripts/validate.py
```

Ela deve imprimir `OK`: o grafo é lido sem erro, o contexto é schema.org, há exatamente uma `Person` com o ORCID do autor, todo `@id` é único e o grafo é o que está registrado em `capture.json`. O lint é `ruff format --check . && ruff check .`.

## Regras

1. **`person.jsonld` é uma cópia do que o site publica.** Nunca o edite à mão; os três campos de contato que `capture.json` lista em `omitted` ficam de fora. Para mudar um fato, mude o site, capture de novo o primeiro bloco `application/ld+json` da página inicial, troque o arquivo e rode `python3 -I scripts/validate.py --record <utc-time>`. Funcionalidade nova (um script, uma verificação, uma tabela) vem com um teste em `tests_readme/` (`python3 -I -m unittest discover -s tests_readme`), adicionado no mesmo pull request; o CI roda a suíte em todo pull request.
2. **Nenhum dado privado.** Só o que o site já mostra publicamente; nenhum caminho pessoal, token ou endereço de e-mail privado.

## Boas-vindas

Uma correção factual (cite a fonte do fato), um link que não funciona mais, um identificador ou idioma que falta, ou uma falha da verificação numa cópia sem alterações: abra uma issue pública.

## Segurança

Relate vulnerabilidades de forma privada por meio do relato privado de vulnerabilidades do GitHub; veja `SECURITY.md`.

A participação segue o [Código de Conduta](../../CODE_OF_CONDUCT.md).
