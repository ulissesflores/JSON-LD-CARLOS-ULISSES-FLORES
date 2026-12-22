<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-pt-BR-dark.svg">
  <img alt="JSON-LD-CARLOS-ULISSES-FLORES: o grafo que ulissesflores.com publica sobre Carlos Ulisses Flores tem 43 nós, uma Person com 15 links sameAs; copiado em 2026-12-22 e verificado por um script." src="assets/brand/banner-pt-BR-light.svg" width="100%">
</picture>

**Os dados estruturados que ulissesflores.com publica sobre Carlos Ulisses Flores, guardados em uma cópia datada que um script consegue conferir: 43 nós, uma Person, 15 links `sameAs`.**

[English](README.md) · **Português (Brasil)** · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

[![CI](https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES/actions/workflows/ci.yml)
![dados e texto: CC BY 4.0](https://img.shields.io/badge/data%20%26%20text-CC--BY--4.0-0f766e)
![código: MIT](https://img.shields.io/badge/code-MIT-0f766e)
![Python 3.12](https://img.shields.io/badge/python-3.12-0f766e)
![capturado em 2026-12-22](https://img.shields.io/badge/captured-2026--12--22-c2410c)

</div>

> [!IMPORTANT]
> **Achado.** O grafo que https://ulissesflores.com/ publicou em **2026-12-22 (08:35 UTC)** tem **43 nós** (as entradas de primeiro
> nível de `@graph`): uma Person com **20 propriedades**, **15 links `sameAs`** e **13 entradas `identifier`** (entre elas ORCID e Lattes),
> as organizações, credenciais, universidades e ocupações para as quais a Person aponta e os nós de site do grafo.
> Três campos de contato de uma organização ficaram fora da cópia; o resto é o grafo como a página o publicou, e o SHA-256 da
> cópia está registrado em `capture.json`.

> [!WARNING]
> **Uma cópia datada, não a página original nem um certificado de veracidade.** O site é a fonte; esta cópia reflete o conteúdo no momento da captura e
> pode diferir da página no ar hoje. O repositório confere a **forma** do grafo e se o grafo é **idêntico ao que foi capturado**. Não
> confere se cada afirmação é verdadeira nem se cada endereço ainda responde.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-pt-BR-dark.svg">
  <img alt="43 nós de primeiro nível no grafo: pessoa, organizações, credenciais, universidades, ocupações e sites; 20 propriedades do único nó Person; 15 links sameAs da Person para perfis e páginas em outros lugares; 3 campos de contato da organização deixados fora desta cópia" src="assets/brand/cards-pt-BR-light.svg" width="100%">
</picture>

Este repositório não acompanha artigo. A fonte é a página inicial de <https://ulissesflores.com/>, cujo primeiro bloco
`application/ld+json` traz um grafo schema.org: a pessoa, e as organizações, credenciais, ocupações e sites
descritos em torno dela.

## O que isto contribui

1. **Uma cópia que se pode citar e comparar.** `person.jsonld` é o grafo como foi capturado, formatado para leitura, com a data da captura e
   dois hashes em `capture.json`: um do bloco como foi publicado e um da cópia.
2. **Dados de desambiguação em um só lugar.** Os identificadores (ORCID e Lattes entre 13), os 15 links `sameAs` e as propriedades de
   desambiguação do próprio grafo, disponíveis para programas sem extrair dados da página.
3. **Uma verificação que roda offline.** `scripts/validate.py` confere a forma do grafo e se o grafo é idêntico ao que foi capturado, e
   `tests_readme/` confere os números desta página com o arquivo de onde eles são lidos.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-pt-BR-dark.svg">
  <img alt="Nós de primeiro nível do grafo por tipo do schema.org: WebSite 15, EducationalOccupationalCredential 9, CollegeOrUniversity 7, Organization 6, Occupation 3, Person 1, Outros 2" src="assets/brand/chart-pt-BR-light.svg" width="100%">
</picture>

## Veja funcionando

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/validate-dark.gif">
  <img alt="Gravação de terminal: python3 -I scripts/validate.py imprime OK e o hash do grafo; em seguida os testes do README passam" src="assets/demo/validate-light.gif" width="760">
</picture>
</p>

## Em resumo

| | |
|---|---|
| Fonte | o primeiro bloco `application/ld+json` da página inicial de https://ulissesflores.com/ |
| Capturado | 2026-12-22, 08:35 UTC |
| Fora da cópia | 3 campos de contato de uma organização, listados com o motivo em `capture.json` |
| Grafo | 43 nós, um deles a Person |
| Hash | SHA-256 da forma canônica, em `capture.json` (`canonical_sha256`) |
| Código | só a biblioteca padrão do Python 3 |
| Licença | dados e texto CC BY 4.0, código MIT |

## Início rápido

```bash
git clone https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES.git
cd JSON-LD-CARLOS-ULISSES-FLORES
python3 -I scripts/validate.py
python3 -I -m unittest discover -s tests_readme
```

Saída esperada:

```text
NOTE plain http address kept as published: http://lattes.cnpq.br/6905246706890561
OK 985dcc02de2536cdcb9d76bd82c59bb05597879721066f3f1e7c5210e801965f
....................
----------------------------------------------------------------------
Ran 20 tests in 0.02s

OK
```

A linha `NOTE` não é falha: o próprio site publica esse endereço com `http` sem criptografia, e a cópia o mantém como foi
publicado.

## Resultados

**O que o grafo contém.** Os 43 nós de primeiro nível por tipo do schema.org
([`capture.json`](capture.json) e [`person.jsonld`](person.jsonld) são as únicas entradas):

| Tipo | Nós | O que são |
|---|---:|---|
| `WebSite` | 15 | registros de site: a página inicial (listada duas vezes) e os demais sites citados no grafo |
| `EducationalOccupationalCredential` | 9 | graus acadêmicos e programas de estudo (um em andamento), cursos de extensão, um estágio e credenciais digitais |
| `CollegeOrUniversity` | 7 | as instituições por trás das credenciais |
| `Organization` | 6 | registros do tipo `Organization` |
| `Occupation` | 3 | ocupações da Person |
| `Person` | 1 | a pessoa de quem o site trata |
| Outros | 2 | uma organização governamental e um serviço profissional |

**Para onde a Person aponta.** Toda referência `@id` da Person resolve para um nó do grafo (um teste confere).

| Propriedade | Entradas | Aponta para |
|---|---:|---|
| `sameAs` | 15 | perfis e páginas em outros lugares, entre eles a página inicial |
| `identifier` | 13 | identificadores (entre eles ORCID e Lattes) e pontuações |
| `hasCredential` | 9 | nós de credencial |
| `alumniOf` | 7 | nós de universidade |
| `memberOf` | 6 | nós de organização |
| `affiliation` | 6 | nós de organização |
| `hasOccupation` | 3 | nós de ocupação |
| `knowsAbout` | 21 | assuntos em texto simples |

O grafo não declara DOI nem lista de publicações: ele identifica a pessoa, não cataloga obras.

## O que é e o que não é afirmado

| Afirmado (e testado) | Não afirmado |
|---|---|
| O arquivo é analisado sem erro, o contexto é schema.org, exatamente uma `Person` contém o identificador ORCID 0000-0002-6034-7765 e nenhum par de nós de primeiro nível compartilha um `@id` | Que alguma afirmação do grafo seja verdadeira: títulos, datas, credenciais, afiliações |
| `person.jsonld` é o grafo que `capture.json` registra, pelo SHA-256 da forma canônica | Que a cópia seja igual à página no ar hoje: o site é a fonte da verdade |
| Os 3 campos de contato deixados fora não estão na cópia e estão listados com o motivo | Que os endereços do grafo respondam: o repositório não os consulta |
| Os números principais, as duas tabelas e os textos das figuras são lidos do arquivo e conferidos por `tests_readme/` | Que todas as propriedades sejam termos válidos do schema.org: o vocabulário não é validado |

## Integridade

Não há selo de integridade da árvore de arquivos nem carimbo de tempo de terceiros: o repositório é pequeno, e a verificação offline se baseia no hash da cópia registrado em `capture.json`.

```bash
python3 -I scripts/validate.py       # recalcula o hash de person.jsonld e compara com capture.json
python3 -I -m unittest discover -s tests_readme   # números, figuras, cinco READMEs, estrutura do grafo
```

- `canonical_sha256` é o SHA-256 de `person.jsonld` na forma canônica (`json.dumps` com chaves ordenadas, separadores compactos e `ensure_ascii=False`, codificado em UTF-8); o validador o recalcula. É a convenção deste repositório, não uma canonicalização padrão de grafos JSON-LD.
- `published_canonical_sha256` é o mesmo hash do bloco como a página o publicou na captura, antes de os três campos serem retirados. Ele é registrado, não verificado offline: o bloco original não está no repositório.
- Se o site mudar, a cópia é substituída por uma nova captura: `person.jsonld` e `capture.json` são atualizados juntos, e `python3 scripts/validate.py --record <data e hora UTC>` reescreve a data da captura e o hash da cópia (não os campos omitidos nem o hash do bloco publicado).

## Estrutura

```text
person.jsonld          o grafo, formatado, sem os 3 campos listados em capture.json
capture.json           fonte, data da captura, campos omitidos e o motivo, os dois hashes
scripts/validate.py    a verificação que roda no CI
tests_readme/          verifica os números desta página, as figuras, os cinco READMEs e o grafo
assets/brand/          banner, cartões de achado e gráfico desenhados por código a partir de person.jsonld; marca do laboratório
assets/demo/           gravação da execução da verificação no terminal
docs/adr/              decisões
docs/community/        guia de contribuição e código de conduta em mais quatro idiomas
.github/               CI, CodeQL, Scorecard, Dependabot, formulários de issue e de pull request
```

## Como contribuir

Uma correção factual (com a fonte), um link que deixou de funcionar ou um identificador que falta: abra uma issue. O guia está em
[CONTRIBUTING.md](CONTRIBUTING.md), em inglês, [português](docs/community/CONTRIBUTING.pt-BR.md), [español](docs/community/CONTRIBUTING.es.md),
[italiano](docs/community/CONTRIBUTING.it.md) e [עברית](docs/community/CONTRIBUTING.he.md). O código de conduta é
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Vulnerabilidades seguem pelo relato privado em [SECURITY.md](SECURITY.md).

## Autoria

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Site](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Como citar

Até a emissão de um DOI, cite o repositório, a versão e a captura (data e hash estão em `capture.json`):

```bibtex
@dataset{flores_jsonld_identity_record,
  author  = {Flores, Carlos Ulisses},
  title   = {JSON-LD identity record of Carlos Ulisses Flores},
  year    = {2026},
  version = {0.1.0},
  note    = {Capture of 2026-12-22T08:35:17Z; canonical_sha256 985dcc02de2536cdcb9d76bd82c59bb05597879721066f3f1e7c5210e801965f},
  url     = {https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES}
}
```

Metadados legíveis por máquina: [`CITATION.cff`](CITATION.cff) (o GitHub mostra o botão "Cite this repository"),
[`codemeta.json`](codemeta.json) e [`.zenodo.json`](.zenodo.json). A captura se identifica pelo hash em `capture.json`.

## Licença

Dados e texto: [CC BY 4.0](LICENSE). Código (`scripts/`, `assets/brand/make_brand.py`, `tests_readme/`): [MIT](LICENSES/MIT.txt), como diz o cabeçalho
de cada arquivo. A marca do Codex Hash Research Laboratory (`assets/brand/lab-lockup-*.png`) não é coberta por nenhuma das duas licenças;
veja o [`NOTICE`](NOTICE).

## Referências de ancoragem

- schema.org, `Person`: <https://schema.org/Person>
- JSON-LD 1.1, Recomendação do W3C (2020): <https://www.w3.org/TR/json-ld11/>
- Registro ORCID de Carlos Ulisses Flores: <https://orcid.org/0000-0002-6034-7765>
