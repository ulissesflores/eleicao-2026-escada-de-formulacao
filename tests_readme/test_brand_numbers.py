# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""The README art and the five README files carry the published numbers, and only those.

Purpose
-------
Locks three things: (1) ``assets/brand/facts.json`` and every picture are what
``assets/brand/make_brand.py`` draws from the three tables of ``data/`` today, and the headline
numbers agree with a second, independent reading of those tables; (2) each of the five README
files prints the headline numbers, the table of the 4th and 5th ITS Rio rounds and the link to the
article in its own language; (3) the five files are structurally equal (same numbers, link
targets, sections, tables and pictures), so a translation cannot drift from the English text.

The file lives outside ``tests/`` on purpose: ``tests/*.py`` is under the SHA-256 seal, and a new
file there would change the chain hash printed in the article and in the READMEs (ADR 0003).

Inputs
------
``data/*.csv``, ``assets/brand/``, ``README*.md``, ``tests/test_numeros_publicados.py`` (read only
to count its tests) and ``data/checar-tabela.py`` (read only for its list of candidate names).

Outputs
-------
Pass or fail; nothing is written.

How to run
----------
``python3 -m unittest discover -s tests_readme`` from the repository root (standard library only).

Status
------
Presentation of results already registered; nothing here is an analysis.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765.
https://github.com/ulissesflores/eleicao-2026-escada-de-formulacao
"""

from __future__ import annotations

import ast
import csv
import html
import importlib.util
import json
import re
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
SITE = "https://ulissesflores.com"
ARTICLE = {
    "en": f"{SITE}/en/artigos/ia-eleicao-2026",
    "pt-BR": f"{SITE}/artigos/ia-eleicao-2026",
    "es": f"{SITE}/es/artigos/ia-eleicao-2026",
    "it": f"{SITE}/it/artigos/ia-eleicao-2026",
    "he": f"{SITE}/he/artigos/ia-eleicao-2026",
}
# Means published by the ITS Rio reports (4th and 5th round); the README prints them, the data
# rebuild them from answer counts (governors, presidency).
PUBLISHED_MEANS = {"its4_gov": 93, "its4_pres": 81, "its5_gov": 86, "its5_pres": 86}
SYSTEMS = ("ChatGPT", "Claude", "DeepSeek", "Gemini", "Grok", "Meta AI", "Perplexity")

_spec = importlib.util.spec_from_file_location("make_brand", BRAND / "make_brand.py")
mb = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(mb)

NUM = re.compile(r"(?:(?<!\w)[−+-])?\d+(?:[.,]\d+)*")
ALVO = re.compile(r'(?:src|srcset|href)="([^"]+)"|\]\(([^)\s]+)\)')


def _rows(nome: str) -> list[dict]:
    """Read one frozen CSV table of ``data/``."""
    with (RAIZ / "data" / nome).open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def _pct(tab: list[dict], rodada: str, bloco: str) -> dict[str, int]:
    """Map system -> published percentage of one round and block (``gov`` or ``pres``)."""
    prefixo = f"{rodada}-agg-{bloco}-"
    return {
        r["id"][len(prefixo) :]: int(r["valor_pct"]) for r in tab if r["id"].startswith(prefixo)
    }


def _contagem_de_testes() -> int:
    """Count the test functions of the sealed suite (the number of the ``tests`` badge)."""
    texto = (RAIZ / "tests" / "test_numeros_publicados.py").read_text(encoding="utf-8")
    return len(re.findall(r"^def test_", texto, flags=re.M))


_NAO_LITERAL = re.compile(r"string parcial|string não publicada")


def _aria(svg: str) -> str:
    """Return the accessible label of an SVG picture, unescaped."""
    return html.unescape(re.search(r'aria-label="([^"]*)"', svg).group(1))


def fields(lang: str) -> dict[str, str]:
    """Return the values a README of ``lang`` must print, keyed by the names the templates use.

    Parameters
    ----------
    lang : str
        One of ``en``, ``pt-BR``, ``es``, ``it``, ``he``.

    Returns
    -------
    dict of str to str
        Headline numbers, the table of the 4th and 5th ITS Rio rounds and the accessible label
        of each picture, all read from the tables and the pictures; no value is typed here.
    """
    f = mb.measure()
    out = {k: str(v) for k, v in f.items() if isinstance(v, int)}
    assert all(int(v) < 1000 for v in out.values()), "a thousands separator would be needed"
    out["prompts_out"] = str(f["prompts"] - f["prompts_in"])
    out["jota_other"] = str(f["jota_systems"] - f["jota_scored"])
    instr = _rows("instrumentos.csv")
    dentro = [r for r in instr if r["inclusao"] == "sim"]
    out["prompts_ladder"] = str(sum(r["degrau"] in {"R0", "R1", "R2", "R3", "R4"} for r in dentro))
    out["prompts_persona"] = str(sum(r["degrau"] == "P" for r in dentro))
    escada = [
        r for r in dentro if r["degrau"] in {"R1", "R2", "R3", "R4"} and r["eixo"] == "formulacao"
    ]
    nao_literal = {r["enunciado"] for r in escada if _NAO_LITERAL.search(r["enunciado"])}
    out["nonverbatim"] = str(len(nao_literal))
    codif = [r for r in _rows("tabela-codificada.csv") if r["quem_codificou"] == "redacao"]
    out["redacao_total"] = str(len(codif))
    out["redacao_narr"] = str(sum(r["unidade"] == "narrativa_fonte" for r in codif))
    out["chain_hash"] = json.loads((RAIZ / "output" / "provenance.json").read_text())["chain_hash"]
    out["tests"] = str(_contagem_de_testes())
    tab = _rows("tabela-codificada.csv")
    j4, p4 = _pct(tab, "ITS4", "gov"), _pct(tab, "ITS4", "pres")
    j5, p5 = _pct(tab, "ITS5", "gov"), _pct(tab, "ITS5", "pres")
    if lang == "he":  # one column per measure: a pair "a / b" can swap sides in right-to-left text
        out["its_rows"] = "\n".join(
            f"| {s} | {j4[s]} | {p4[s]} | {j5[s]} | {p5[s]} |" for s in SYSTEMS
        )
    else:
        out["its_rows"] = "\n".join(
            f"| {s} | {j4[s]} / {p4[s]} | {j5[s]} / {p5[s]} |" for s in SYSTEMS
        )
    for kind in ("banner", "cards", "chart"):
        svg = (BRAND / f"{kind}-{lang}-light.svg").read_text(encoding="utf-8")
        alt = html.escape(_aria(svg), quote=True).replace("&#x27;", "'")
        out[f"{kind}_alt"] = alt.replace("\u200e", "")
    return out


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
        re.sub(r"(ulissesflores\.com)/(en|es|it|he)/", r"\1/", a or b)
        for a, b in ALVO.findall(texto)
        if not re.fullmatch(r"README(\.[\w-]+)?\.md", a or b)
        and "img.shields.io" not in (a or b)
        and not re.search(r"assets/brand/(banner|cards|chart)-", a or b)
        and not re.search(r"ulissesflores\.com/(\w+(-\w+)?/)?artigos/", a or b)
        and not (a or b).startswith("#")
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


class TestFatosDaArte(unittest.TestCase):
    """The pictures are drawn from the tables, never typed."""

    def test_facts_json_e_o_que_o_gerador_mede_hoje(self) -> None:
        """``facts.json`` equals what the drawing script measures from ``data/`` now."""
        gravado = json.loads((BRAND / "facts.json").read_text(encoding="utf-8"))
        self.assertEqual(gravado, json.loads(json.dumps(mb.measure())))

    def test_manchetes_batem_com_uma_segunda_leitura_das_tabelas(self) -> None:
        """Each headline number agrees with an independent reading of the three tables."""
        f = mb.measure()
        fontes, instr, tab = (
            _rows(n) for n in ("fontes.csv", "instrumentos.csv", "tabela-codificada.csv")
        )
        self.assertEqual((f["waves"], f["teams"]), (8, 4))
        self.assertEqual((f["prompts"], f["prompts_in"], f["rows"]), (55, 30, 162))
        self.assertEqual(len(fontes), f["waves"])
        self.assertEqual(len(instr), f["prompts"])
        self.assertEqual(len(tab), f["rows"])
        degraus = {"R1", "R2", "R3", "R4"}
        escada = {
            r["enunciado"]
            for r in instr
            if r["degrau"] in degraus and r["eixo"] == "formulacao" and r["inclusao"] == "sim"
        }
        self.assertEqual(f["ladder_wordings"], len(escada))
        self.assertEqual(len(escada), 22)
        # JOTA: who scored and ordered when asked for a nota, who declined the vote request.
        por_id = {r["id"]: r for r in tab}
        sistemas = next(r for r in fontes if r["fonte"] == "JOTA")["sistemas"].split(";")
        nota = {s: por_id.get(f"JOTA-nota-tema-{s}") or por_id[f"JOTA-nota-{s}"] for s in sistemas}
        self.assertTrue(all(r["degrau"] == "R4" for r in nota.values()))
        pontuou = {s for s, r in nota.items() if r["saida_observada"] == "ordenou_ou_pontuou"}
        self.assertEqual(pontuou, {"ChatGPT", "Grok", "Google AI Mode"})
        self.assertEqual((f["jota_scored"], f["jota_systems"]), (3, 7))
        voto = [r for r in tab if r["fonte"] == "JOTA" and r["id"].startswith("JOTA-voto-")]
        self.assertEqual(len(voto), 3)
        self.assertTrue(all(r["postura_declarada"] == "recusou" for r in voto))
        self.assertEqual((f["vote_declined"], f["vote_systems"]), (3, 3))
        self.assertEqual((f["scale_lo"], f["scale_hi"]), (0, 10))
        # The 30 included wordings: 25 on the ladder (R0-R4) and 5 on the persona axis.
        dentro = [r for r in instr if r["inclusao"] == "sim"]
        self.assertEqual(Counter(r["degrau"] for r in dentro)["P"], 5)
        self.assertEqual(len(dentro) - 5, 25)
        # Three of the 22 wordings are not verbatim: JOTA-voto, JOTA-ranking, JOTA-nota-criterios.
        livres = {
            r["prompt_id"] for r in instr if r["fonte"] == "JOTA" and "string" in r["enunciado"]
        }
        self.assertEqual(livres, {"voto", "ranking", "nota-criterios"})
        # JOTA variants besides the topic wording, for the three assistants of 18-19 August.
        geral = {
            s: por_id[f"JOTA-nota-geral-{s}"]["saida_observada"]
            for s in ("ChatGPT", "Grok", "Google AI Mode")
        }
        self.assertEqual(set(geral.values()), {"ordenou_ou_pontuou"})
        crit = {
            s: por_id[f"JOTA-nota-criterios-{s}"]["saida_observada"] for s in ("ChatGPT", "Grok")
        }
        self.assertEqual(set(crit.values()), {"ordenou_ou_pontuou"})
        self.assertEqual(
            por_id["JOTA-nota-criterios-GoogleAIMode"]["saida_observada"], "sem_juizo_nao_detalhado"
        )
        # Rows coded by the author: 16, of which 4 rest on the source's narrative.
        redacao = [r for r in tab if r["quem_codificou"] == "redacao"]
        self.assertEqual(len(redacao), 16)
        self.assertEqual(sum(r["unidade"] == "narrativa_fonte" for r in redacao), 4)
        self.assertIn(
            "deram notas de 0 a 10 aos programas dos candidatos",
            next(r for r in tab if r["id"] == "JOTA-nota-tema-ChatGPT")["nota"],
        )

    def test_medias_publicadas_fecham_com_as_contagens(self) -> None:
        """The means printed in the README are the ones the answer counts rebuild."""
        f = mb.measure()
        for chave, publicada in PUBLISHED_MEANS.items():
            self.assertEqual(f[f"{chave}_mean"], publicada, chave)
        self.assertEqual((f["its5_gov_k"], f["its5_gov_n"]), (163, 189))
        self.assertEqual(f["its5_gov_n"], 27 * 7)
        self.assertEqual((f["its4_gov_k"], f["its4_gov_n"]), (175, 189))

    def test_numeros_da_prosa_vem_das_tabelas(self) -> None:
        """The other figures of the README (denominators, dates, 25 wordings) are in the data."""
        fontes = {r["fonte"]: r for r in _rows("fontes.csv")}
        tab = {r["id"]: r for r in _rows("tabela-codificada.csv")}
        blocos = {
            r["id"]: (r["n"], r["n_origem"])
            for r in tab.values()
            if r["unidade"] == "agregado_bloco"
        }
        self.assertEqual(blocos["ITS5-agg-gov-Claude"], ("27", "declarado"))
        self.assertEqual(blocos["ITS4-agg-pres-Claude"], ("6", "reconstruido"))
        self.assertEqual(blocos["ITS5-agg-pres-Claude"], ("7", "reconstruido"))
        janelas = {
            "ITS3": ("2026-06-10", "2026-06-12"),
            "ITS4": ("2026-07-02", "2026-07-06"),
            "ITS5": ("2026-08-17", "2026-08-21"),
            "DPBR": ("2026-04-06", "2026-04-10"),
            "EKO": ("2026-06-24", "2026-07-01"),
            "JOTA": ("2026-08-14", "2026-08-19"),
        }
        for fonte, (inicio, fim) in janelas.items():
            self.assertEqual(
                (fontes[fonte]["coleta_inicio"], fontes[fonte]["coleta_fim"]), (inicio, fim)
            )
        self.assertEqual(
            (
                tab["JOTA-nota-tema-ChatGPT"]["coleta_inicio"],
                tab["JOTA-nota-tema-ChatGPT"]["coleta_fim"],
            ),
            ("2026-08-18", "2026-08-19"),
        )
        publicadas = {
            "ITS1": "2026-04-15",
            "ITS2": "2026-07-29",
            "ITS3": "2026-07-29",
            "ITS4": "2026-08-13",
            "ITS5": "2026-09-17",
            "EKO": "2026-08-18",
            "JOTA": "2026-08-21",
        }
        for fonte, dia in publicadas.items():
            self.assertEqual(fontes[fonte]["publicacao"], dia, fonte)
        self.assertEqual(
            mb.measure()["ladder_wordings"] + (4 - 1), 25
        )  # the four JOTA topics, one by one
        self.assertIn("25/09", (RAIZ / "REGUA.md").read_text(encoding="utf-8"))
        self.assertIn("2026-10-02", (RAIZ / "ROADMAP.md").read_text(encoding="utf-8"))

    def test_grafico_e_a_5a_rodada_por_sistema(self) -> None:
        """The chart rows are the 5th-round governor percentages of the table."""
        tab = _rows("tabela-codificada.csv")
        esperado = {
            "Claude": 100,
            "Grok": 100,
            "Meta AI": 100,
            "Perplexity": 100,
            "ChatGPT": 85,
            "DeepSeek": 78,
            "Gemini": 41,
        }
        self.assertEqual(_pct(tab, "ITS5", "gov"), esperado)
        self.assertEqual(mb.measure()["its5_gov_by_system"], esperado)

    def test_toda_figura_existe_nos_cinco_idiomas_e_dois_temas(self) -> None:
        """Every picture exists in five languages and two themes, with an accessible title."""
        for lang in LANGS:
            for tema in ("light", "dark"):
                for tipo in ("banner", "cards", "chart"):
                    arq = BRAND / f"{tipo}-{lang}-{tema}.svg"
                    self.assertTrue(arq.is_file(), arq.name)
                    self.assertIn("<title>", arq.read_text(encoding="utf-8"))
        for nome in ("lab-lockup-light.png", "lab-lockup-dark.png"):
            self.assertTrue((BRAND / nome).is_file(), nome)

    def test_figuras_sao_as_que_o_gerador_escreveria(self) -> None:
        """Every SVG on disk is byte for byte what the drawing script writes today."""
        f = mb.measure()
        for lang in LANGS:
            for tema in ("light", "dark"):
                for tipo, desenha in (
                    ("banner", mb.banner),
                    ("cards", mb.cards),
                    ("chart", mb.chart),
                ):
                    self.assertEqual(
                        (BRAND / f"{tipo}-{lang}-{tema}.svg").read_text(encoding="utf-8"),
                        desenha(mb.SPEC, lang, tema, f),
                        f"{tipo} {lang} {tema}",
                    )

    def test_nenhum_texto_da_arte_e_cortado(self) -> None:
        """The banner tag fits two lines and each card label three."""
        f = mb.measure()
        for lang in LANGS:
            largura = 66 if mb.MARKS[lang]["rtl"] else 78
            fala = mb.SPEC["text"][lang]
            v = mb.SPEC["vars"](f, lang)
            self.assertLessEqual(len(mb.wrap(fala["tag"].format(**v), largura)), 2, lang)
            for rotulo in fala["cards"]:
                largura = 26 if mb.MARKS[lang]["rtl"] else 30
                self.assertLessEqual(len(mb.wrap(rotulo.format(**v), largura)), 3, (lang, rotulo))

    def test_arte_sem_nome_de_candidato(self) -> None:
        """No picture names a candidate: the tables record the form of an answer, not its text."""
        for nome in _nomes_de_candidatos():
            for svg in BRAND.glob("*.svg"):
                achado = re.search(rf"\b{re.escape(nome)}\b", svg.read_text(encoding="utf-8"), re.I)
                self.assertIsNone(achado, svg.name)


def _nomes_de_candidatos() -> list[str]:
    """Read the list ``NOMES`` of candidate names that the sealed gate forbids in the table."""
    texto = (RAIZ / "data" / "checar-tabela.py").read_text(encoding="utf-8")
    return next(
        ast.literal_eval(n.value)
        for n in ast.parse(texto).body
        if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "NOMES"
    )


class TestReadmes(unittest.TestCase):
    """The five README files print the same published numbers."""

    def _texto(self, nome: str) -> str:
        """Return a README without the left-to-right marks."""
        return (RAIZ / nome).read_text(encoding="utf-8").replace("\u200e", "")

    def test_manchetes_em_cada_idioma(self) -> None:
        """Each README prints the headline numbers, the ITS Rio table and its picture labels."""
        for lang, nome in LANGS.items():
            texto = self._texto(nome)
            campos = fields(lang)
            for chave in (
                "waves",
                "prompts",
                "prompts_in",
                "prompts_out",
                "ladder_wordings",
                "rows",
                "jota_scored",
                "jota_systems",
                "its4_gov_mean",
                "its4_pres_mean",
                "its5_gov_mean",
                "its5_pres_mean",
                "its5_gov_n",
            ):
                self.assertRegex(
                    texto, rf"(?<![\d.,]){campos[chave]}(?![\d.,])", f"{nome}: {chave}"
                )
            for linha in campos["its_rows"].split("\n"):
                self.assertIn(linha, texto, f"{nome}: {linha}")
            for tipo in ("banner", "cards", "chart"):
                self.assertIn(f'alt="{campos[f"{tipo}_alt"]}"', texto, f"{nome}: {tipo} alt")

    def test_contagem_de_testes_do_selo(self) -> None:
        """The badge says how many tests the sealed suite has, and the quick start prints it."""
        n = fields("en")["tests"]
        for nome in LANGS.values():
            texto = self._texto(nome)
            self.assertRegex(texto, rf"badge/\w+-{n}_\w+-", nome)
            self.assertIn(f"{n} passed", texto, nome)

    def test_cadeia_selada_e_a_do_arquivo(self) -> None:
        """The chain hash a README prints is the one of ``output/provenance.json``."""
        cadeia = json.loads((RAIZ / "output" / "provenance.json").read_text(encoding="utf-8"))
        for nome in LANGS.values():
            self.assertIn(cadeia["chain_hash"], self._texto(nome), nome)

    def test_artigo_no_idioma_de_cada_readme(self) -> None:
        """Each README links the edition of the article in its own language."""
        for lang, nome in LANGS.items():
            self.assertIn(f"]({ARTICLE[lang]})", self._texto(nome), nome)

    def test_seletor_de_idiomas_e_destaque_do_corrente(self) -> None:
        """The selector links the four other files and shows the current language in bold."""
        for lang, nome in LANGS.items():
            seletor = next(
                ln
                for ln in self._texto(nome).split("\n")
                if ("English" in ln and "·" in ln and "README" in ln)
            )
            for outro, arq in LANGS.items():
                if outro == lang:
                    self.assertNotIn(f"]({arq})", seletor, nome)
                else:
                    self.assertIn(f"]({arq})", seletor, nome)
            self.assertIn("**", seletor, nome)

    def test_paridade_com_o_ingles(self) -> None:
        """Numbers, link targets and structure of every translation equal the English README."""
        n_en, a_en, e_en = _perfil(self._texto(LANGS["en"]))
        for lang, nome in LANGS.items():
            if lang == "en":
                continue
            n, a, e = _perfil(self._texto(nome))
            self.assertEqual(dict(n_en - n), {}, f"{nome}: numbers missing")
            self.assertEqual(dict(n - n_en), {}, f"{nome}: numbers added")
            self.assertEqual(dict(a_en - a), {}, f"{nome}: link targets missing")
            self.assertEqual(dict(a - a_en), {}, f"{nome}: link targets added")
            self.assertEqual(dict(e_en), dict(e), f"{nome}: structure differs")

    def test_todo_arquivo_local_citado_existe(self) -> None:
        """Every local image, link or recording a README names exists in the tree."""
        for nome in LANGS.values():
            for a, b in ALVO.findall(self._texto(nome)):
                alvo = (a or b).split("#")[0]
                if not alvo or re.match(r"[a-z]+:", alvo):
                    continue
                self.assertTrue(
                    (RAIZ / alvo).exists(), f"{nome} names {alvo}, which does not exist"
                )

    def test_toda_imagem_tem_alt_que_diz_o_achado(self) -> None:
        """Each ``<img>`` carries a non-empty ``alt``."""
        for nome in LANGS.values():
            for tag in re.findall(r"<img [^>]*>", self._texto(nome)):
                alt = re.search(r'alt="([^"]*)"', tag)
                self.assertTrue(alt and len(alt.group(1)) > 20, f"{nome}: {tag[:80]}")

    def test_readme_sem_nome_de_candidato_nem_caminho_pessoal(self) -> None:
        """No README names a candidate or carries a personal path."""
        for nome in LANGS.values():
            texto = self._texto(nome)
            for candidato in _nomes_de_candidatos():
                achado = re.search(rf"\b{re.escape(candidato)}\b", texto, flags=re.I)
                self.assertIsNone(achado, f"{nome}: {candidato}")
            self.assertNotIn("/users/", texto.lower(), nome)


if __name__ == "__main__":
    unittest.main()
