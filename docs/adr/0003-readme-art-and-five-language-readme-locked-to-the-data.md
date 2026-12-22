<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 3. README art and five-language README drawn from the data, numbers checked by tests

- Status: accepted
- Date: 2026-12-22

## Context

The README is the first thing a reader sees, and the numbers on it are claims. This repository's published numbers
are asserted by `tests/`, under a SHA-256 seal (`tests/*.py`, `data/*.csv`, `data/checar-tabela.py`, `REGUA.md`,
`run_all.py`). The chain hash is the identity of the sealed state (it is printed in `output/` and in the README), so nothing under the seal can change. The README
also had to say what the tables support and no more: a dated photograph of eight published collections, with no
measurement of its own and no election result.

## Decision

1. `assets/brand/make_brand.py` draws the banner, four finding cards and one bar chart in five languages (en, pt-BR,
   es, it, he) and two themes, and writes `assets/brand/facts.json`. Every number is read from the three CSV tables in
   `data/`; none is typed. The chart shows one round only (5th ITS Rio round, governors), because the ruler (`REGUA.md`
   §7) restricts comparing rounds. The Hebrew files are drawn right to left.
2. `README.md` is in English; `README.pt-BR.md`, `README.es.md`, `README.it.md` and `README.he.md` follow it, each with
   the language selector and a link to the edition of the article in its own language. The ruler, the CSV column names and
   the code comments stay in Portuguese, because they are under the seal.
3. `tests_readme/test_brand_numbers.py` checks the art and the READMEs (selected numbers, tables and structure; it does not judge whether every sentence is true): `facts.json` and every SVG equal what the script
   draws today; the headline numbers equal a second, independent reading of the tables; the means printed from the ITS
   Rio reports equal the means rebuilt from answer counts; each README prints them, in its own language; the five READMEs
   are structurally equal. It lives **outside** `tests/` on purpose: a new file there would enter the glob `tests/*.py`
   and change the chain hash. The CI runs it as one extra step; `pytest` and `run_all.py` do not
   (`testpaths` is unchanged), so the sealed count of 30 tests does not move.
4. `assets/demo/` holds the terminal recording of `python3 -I run_all.py`. It prints the chain hash, so it stays outside the seal
   and is recorded last.

## Alternatives considered

- Put the test in `tests/`: rejected, it would change the seal and its chain hash.
- Reseal and bump the version: rejected, it breaks the identity between the sealed files and the released version (v1.0.0).
- Hand-drawn images or numbers typed in the README: rejected, they cannot be locked to the data.
- A chart comparing the 4th and 5th rounds: rejected for now; that comparison is the article's reading and the ruler
  limits it.

## Consequences

- The README numbers cannot drift from the CSVs without the CI turning red; the art and the READMEs are not covered by
  the seal, so a README can still be edited without a new version.
- The Python files under `assets/brand/` and `tests_readme/` are code under Apache-2.0; the art they draw is CC BY 4.0 and
  the laboratory mark is outside both licenses (`NOTICE`).
- Hebrew text mixes Latin words with right-to-left text; the drawing script isolates them explicitly, and the check is
  visual, not automatic.
