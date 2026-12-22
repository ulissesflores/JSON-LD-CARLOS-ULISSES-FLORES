<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Cómo contribuir

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · **Español** · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Gracias por echar un vistazo. Este repositorio guarda una copia fechada de los datos estructurados (JSON-LD) que https://ulissesflores.com/ publica sobre su autor, y un script que comprueba la copia.

## La comprobación

```bash
python3 -I scripts/validate.py
```

Debe imprimir `OK`: el grafo se lee sin error, el contexto es schema.org, hay exactamente una `Person` con el ORCID del autor, cada `@id` es único y el grafo es el que consta en `capture.json`. El lint es `ruff format --check . && ruff check .`.

## Reglas

1. **`person.jsonld` es una copia de lo que publica el sitio.** Nunca lo edites a mano; los tres campos de contacto que `capture.json` enumera en `omitted` quedan fuera. Para cambiar un dato, cambia el sitio, vuelve a capturar el primer bloque `application/ld+json` de la página de inicio, sustituye el archivo y ejecuta `python3 -I scripts/validate.py --record <utc-time>`. Una funcionalidad nueva (un script, una verificación, una tabla) llega con una prueba en `tests_readme/` (`python3 -I -m unittest discover -s tests_readme`), añadida en el mismo pull request; el CI ejecuta la suite en cada pull request.
2. **Ningún dato privado.** Solo lo que el sitio ya muestra públicamente; ninguna ruta personal, token ni dirección de correo privada.

## Bienvenidas

Una corrección factual (cita la fuente del dato), un enlace que ya no funciona, un identificador o idioma que falta, o un fallo de la comprobación en una copia sin modificar: abre una issue pública.

## Seguridad

Informa de las vulnerabilidades en privado mediante el informe privado de vulnerabilidades de GitHub; consulta `SECURITY.md`.

La participación se rige por el [Código de Conducta](../../CODE_OF_CONDUCT.md).
