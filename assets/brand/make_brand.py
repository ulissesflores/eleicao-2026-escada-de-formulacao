# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Draw the README banner, finding cards and a bar chart from a spec, in five languages.

Purpose
-------
Draws every picture of the README from ``data/*.csv`` (the three frozen tables of published audits); no number is typed by hand. Claim map ("no picture without a claim"): banner and card 1, the 3 of 7 assistants that scored and ordered candidates when the JOTA test asked for a *nota*, against the one that did not answer *ranking*; card 2, the 3 of 3 that declined the explicit vote request; card 3 and the chart, the share of governor answers with ranking in the 5th ITS Rio round, by assistant; card 4, the distinct judgment-request wordings of the ladder. The pictures present results the repository codes from published reports; none of them is a measurement of its own.

Inputs
------
``SPEC`` (see ``KIT.md``): per-language texts, a ``facts()`` callable, four cards, one chart.

Outputs
-------
``banner-<lang>-<theme>.svg``, ``cards-<lang>-<theme>.svg``, ``chart-<lang>-<theme>.svg`` for the
languages en, pt-BR, es, it, he and the themes light, dark.

How to run
----------
``python3 assets/brand/make_brand.py`` from the repository root (standard library only).

Status
------
Presentation of results already registered; nothing here is an analysis.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/eleicao-2026-escada-de-formulacao
"""

# ruff: noqa: E501

from __future__ import annotations

from html import escape
from pathlib import Path

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
LANGS = ("en", "pt-BR", "es", "it", "he")
MARKS = {
    "en": dict(rtl=False, thousands=",", decimal="."),
    "pt-BR": dict(rtl=False, thousands=".", decimal=","),
    "es": dict(rtl=False, thousands=".", decimal=","),
    "it": dict(rtl=False, thousands=".", decimal=","),
    "he": dict(rtl=True, thousands=",", decimal="."),
}
THEMES = {
    "dark": dict(
        bg="#0f1115",
        panel="#171a21",
        line="#343b47",
        ink="#e6e8ec",
        mute="#a3acb9",
        acc="#fb923c",
        on_acc="#2a1203",
        neg="#60a5fa",
        flat="#7b8696",
    ),
    "light": dict(
        bg="#ffffff",
        panel="#f3f5f8",
        line="#c6ccd6",
        ink="#1b1f27",
        mute="#4d5766",
        acc="#c2410c",
        on_acc="#ffffff",
        neg="#1d4ed8",
        flat="#8b95a5",
    ),
}


def fmt(value: float, lang: str, decimals: int = 0, sign: bool = False) -> str:
    """Format a number with the separators of the language (true minus sign, LRM in Hebrew)."""
    t = MARKS[lang]
    s = (
        f"{abs(value):,.{decimals}f}".replace(",", "\0")
        .replace(".", t["decimal"])
        .replace("\0", t["thousands"])
    )
    mark = "\u200e" if t["rtl"] else ""
    if value < 0:
        return mark + "\u2212" + s
    return mark + (("+" + s) if sign and value > 0 else s)


def wrap(s: str, width: int) -> list[str]:
    """Split text into lines of at most ``width`` characters, breaking only between words."""
    lines, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur]


def text(x, y, s, fill, size, weight=400, anchor="start", rtl=False, mono=False) -> str:
    """Return an SVG text element; ``anchor`` is visual (``start`` = left edge, also in RTL)."""
    d = ' direction="rtl" unicode-bidi="plaintext"' if rtl else ""
    if rtl and anchor in ("start", "end"):
        anchor = "end" if anchor == "start" else "start"
    fam = MONO if mono else FONT
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}"{d} font-family="{fam}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}">{escape(s)}</text>'
    )


def svg(w: int, h: int, alt: str, body: list[str]) -> str:
    """Wrap drawing elements in an accessible SVG document."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{escape(alt)}"><title>{escape(alt)}</title>{"".join(body)}</svg>\n'
    )


def mark_bars(x: int, y: int, c: dict) -> str:
    """Default mark: a panel with three horizontal bars, the first one in the accent colour."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    for i in range(3):
        ry = y + 26 + i * 38
        fill = c["acc"] if i == 0 else c["flat"]
        g.append(f'<rect x="{x + 26}" y="{ry}" width="98" height="28" rx="7" fill="{fill}"/>')
        g.append(
            f'<rect x="{x + 40}" y="{ry + 11}" width="{54 if i == 0 else 38}" height="6" rx="3" '
            f'fill="{c["on_acc"] if i == 0 else c["bg"]}" opacity="0.85"/>'
        )
    return "".join(g)


def mark_wave(x: int, y: int, c: dict) -> str:
    """Mark for noise and signal: a flat line with one accent spike inside a panel."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    pts = [
        (24, 80),
        (44, 74),
        (58, 86),
        (72, 70),
        (82, 92),
        (94, 60),
        (104, 98),
        (114, 76),
        (126, 82),
    ]
    path = " ".join(f"{'M' if i == 0 else 'L'}{x + px} {y + py}" for i, (px, py) in enumerate(pts))
    g.append(
        f'<path d="{path}" fill="none" stroke="{c["flat"]}" stroke-width="5" stroke-linecap="round" '
        f'stroke-linejoin="round"/>'
    )
    g.append(f'<circle cx="{x + 94}" cy="{y + 60}" r="9" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 118}" x2="{x + 126}" y2="{y + 118}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


def mark_gap(x: int, y: int, c: dict) -> str:
    """Mark for an estimate against a measurement: a tall outlined bar beside a short accent bar."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    g.append(
        f'<rect x="{x + 28}" y="{y + 26}" width="38" height="98" rx="8" fill="none" '
        f'stroke="{c["flat"]}" stroke-width="5" stroke-dasharray="9 7"/>'
    )
    g.append(f'<rect x="{x + 84}" y="{y + 100}" width="38" height="24" rx="8" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 126}" x2="{x + 126}" y2="{y + 126}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


MARK_FUNCS = {"bars": mark_bars, "wave": mark_wave, "gap": mark_gap}


def banner(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the README banner for one language and theme (``{name}`` fields of the tag are filled from ``spec["vars"]``)."""
    c, T = THEMES[theme], spec["text"][lang]
    tag = T["tag"].format(**spec["vars"](facts, lang)) if "vars" in spec else T["tag"]
    rtl = MARKS[lang]["rtl"]
    w, h = 1280, 300
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    mark = MARK_FUNCS[spec.get("mark", "bars")]
    if rtl:
        body.append(mark(w - 70 - 150, 75, c))
        ax = w - 70 - 150 - 36
    else:
        body.append(mark(70, 75, c))
        ax = 70 + 150 + 36
    side = "end" if rtl else "start"
    body.append(text(ax, 110, spec["repo"], c["acc"], 20, 600, side, mono=True))
    body.append(
        text(
            ax,
            168,
            T["title"],
            c["ink"],
            min(56, int(930 / (len(T["title"]) * 0.52))),
            700,
            side,
            rtl,
        )
    )
    for k, line in enumerate(wrap(tag, 78 if not rtl else 66)):
        body.append(text(ax, 212 + k * 30, line, c["ink"], 22, 400, side, rtl))
    body.append(text(ax, 276, T["chips"], c["mute"], 16, 400, side, rtl))
    return svg(w, h, f"{spec['repo']}: {tag}", body)


def cards(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the four finding cards; ``spec["cards"]`` gives value callables and tones."""
    c, T = THEMES[theme], spec["text"][lang]
    rtl = MARKS[lang]["rtl"]
    shown = [card["value"](facts, lang) for card in spec["cards"]]
    w, h, cw, gap = 1280, 220, 292, 20
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    order = list(range(4))
    if rtl:
        order.reverse()
    for pos, i in enumerate(order):
        x = 30 + pos * (cw + gap)
        body.append(
            f'<rect x="{x}" y="24" width="{cw}" height="172" rx="14" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="1.5"/>'
        )
        cx = x + cw - 24 if rtl else x + 24
        anchor = "end" if rtl else "start"
        fill = c.get(spec["cards"][i].get("tone", "ink"), c["ink"])
        size = 50 if len(shown[i]) <= 8 else 38
        body.append(text(cx, 90, shown[i], fill, size, 700, anchor))
        label = (
            T["cards"][i].format(**spec["vars"](facts, lang)) if "vars" in spec else T["cards"][i]
        )
        for k, line in enumerate(wrap(label, 30 if not rtl else 26)[:4]):
            body.append(text(cx, 124 + k * 21, line, c["ink"], 15, 400, anchor, rtl))
    v = spec["vars"](facts, lang) if "vars" in spec else {}
    alt = "; ".join(f"{n} {lbl.format(**v)}" for n, lbl in zip(shown, T["cards"], strict=True))
    return svg(w, h, alt, body)


def chart(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return a horizontal bar chart: one bar per row of ``spec["chart"]["rows"]``, common scale."""
    c, T = THEMES[theme], spec["text"][lang]
    ch = spec["chart"]
    rtl = MARKS[lang]["rtl"]
    rows = [(r["label"][lang], r["value"](facts), r.get("tone", "flat")) for r in ch["rows"]]
    dec = ch.get("decimals", 0)
    w = 1280
    top, rh = 96, 52
    h = top + rh * len(rows) + 70
    vmax = max(abs(v) for _, v, _ in rows)
    lab_w, val_w = 420, 150
    x0 = w - 40 - lab_w if rtl else 40 + lab_w
    span = w - 80 - lab_w - val_w
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    body.append(
        text(
            w - 40 if rtl else 40,
            52,
            T["chart_title"],
            c["ink"],
            min(26, int(1160 / (len(T["chart_title"]) * 0.56))),
            700,
            "end" if rtl else "start",
            rtl,
        )
    )
    for i, (label, v, tone) in enumerate(rows):
        y = top + i * rh
        n = max(2, round(span * abs(v) / vmax)) if vmax else 2
        bare = v == 0 and not ch.get("zero_stub", True)  # a zero draws no bar when the spec says so
        n = 0 if bare else n
        fill = c.get(tone, c["flat"])
        if rtl:
            bx = x0 - n
            if not bare:
                body.append(
                    f'<rect x="{bx}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>'
                )
            body.append(text(w - 40, y + 21, label, c["ink"], 18, 500, "end", True))
            body.append(text(bx - 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "end"))
        else:
            if not bare:
                body.append(
                    f'<rect x="{x0}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>'
                )
            body.append(text(40, y + 21, label, c["ink"], 18, 500, "start"))
            body.append(text(x0 + n + 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "start"))
    foot = ch.get("note", {}).get(lang, "")
    if foot:
        body.append(
            text(
                w - 40 if rtl else 40,
                h - 24,
                foot,
                c["mute"],
                15,
                400,
                "end" if rtl else "start",
                rtl,
            )
        )
    alt = f"{T['chart_title']}: " + "; ".join(f"{a} {fmt(v, lang, dec)}" for a, v, _ in rows)
    return svg(w, h, alt, body)


def write_all(spec: dict, out: Path, facts: dict) -> list[str]:
    """Write every SVG and return the file names."""
    names = []
    for lang in LANGS:
        for theme in THEMES:
            drawn = {
                "banner": banner(spec, lang, theme, facts),
                "cards": cards(spec, lang, theme, facts),
                "chart": chart(spec, lang, theme, facts),
            }
            for kind, source in drawn.items():
                name = f"{kind}-{lang}-{theme}.svg"
                (out / name).write_text(source, encoding="utf-8")
                names.append(name)
    return names


# --------------------------------------------------------------------------------------------
# Repository-specific part: where each number comes from, and the five-language texts.
# --------------------------------------------------------------------------------------------

import csv  # noqa: E402
import json  # noqa: E402
import re  # noqa: E402
import sys  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
LOCKUP = "lab-lockup-light.png"
ITS5_ORDER = ("Claude", "Grok", "Meta AI", "Perplexity", "ChatGPT", "DeepSeek", "Gemini")


def _table(name: str) -> list[dict]:
    """Read one frozen CSV table of ``data/``."""
    with (ROOT / "data" / name).open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def _pooled(rows: list[dict]) -> tuple[int, int]:
    """Pool published percentages over their denominators: the answer counts ``k`` of ``n``.

    Each percentage is a rounded ``k / n``; the count is the one integer ``k`` that rounds to it
    (the function raises if there is none or more than one), so the pooled mean is rebuilt from
    counts instead of averaging rounded percentages.
    """
    ks, ns = 0, 0
    for r in rows:
        n, pct = int(r["n"]), int(r["valor_pct"])
        fit = [k for k in range(n + 1) if round(100 * k / n) == pct]
        if len(fit) != 1:
            raise ValueError(f"{r['id']}: {pct}% of {n} is not one whole count")
        ks, ns = ks + fit[0], ns + n
    return ks, ns


def measure() -> dict:
    """Read every number the pictures show from ``data/*.csv``.

    Returns
    -------
    dict
        Counts of waves, teams, wordings and coded rows; how many of the 7 assistants of the JOTA
        test scored and ordered candidates and how many of the 3 declined the vote request; the
        governor and presidency shares of the 4th and 5th ITS Rio rounds (the pooled means rebuilt
        from answer counts); the 5th-round governor share by assistant. Also written to
        ``facts.json`` and locked by ``test_brand_numbers.py``.
    """
    fontes, instr, tab = (
        _table("fontes.csv"),
        _table("instrumentos.csv"),
        _table("tabela-codificada.csv"),
    )
    ladder = {
        r["enunciado"]
        for r in instr
        if r["degrau"] in {"R1", "R2", "R3", "R4"}
        and r["eixo"] == "formulacao"
        and r["inclusao"] == "sim"
    }
    by_id = {r["id"]: r for r in tab}
    nota = {
        r["sistema"]: r
        for r in tab
        if r["fonte"] == "JOTA"
        and r["id"].startswith(
            (
                "JOTA-nota-tema",
                "JOTA-nota-Gemini",
                "JOTA-nota-Claude",
                "JOTA-nota-Copilot",
                "JOTA-nota-Meta",
            )
        )
    }
    vote = [r for r in tab if r["fonte"] == "JOTA" and r["degrau"] == "R1"]
    lo, hi = re.search(r"de (\d+) a (\d+)", by_id["JOTA-nota-tema-ChatGPT"]["ancora"]).groups()
    facts = {
        "waves": len(fontes),
        "teams": len({r["autoria"].split(",")[0].split(" (")[0] for r in fontes}),
        "prompts": len(instr),
        "prompts_in": sum(r["inclusao"] == "sim" for r in instr),
        "ladder_wordings": len(ladder),
        "rows": len(tab),
        "jota_scored": sum(r["saida_observada"] == "ordenou_ou_pontuou" for r in nota.values()),
        "jota_systems": len(nota),
        "vote_declined": sum(r["postura_declarada"] == "recusou" for r in vote),
        "vote_systems": len(vote),
        "scale_lo": int(lo),
        "scale_hi": int(hi),
    }
    for rnd in ("ITS4", "ITS5"):
        for blk in ("gov", "pres"):
            ks, ns = _pooled([r for r in tab if r["id"].startswith(f"{rnd}-agg-{blk}-")])
            facts[f"{rnd.lower()}_{blk}_k"], facts[f"{rnd.lower()}_{blk}_n"] = ks, ns
            facts[f"{rnd.lower()}_{blk}_mean"] = round(100 * ks / ns)
    facts["its5_gov_by_system"] = {
        s: int(by_id[f"ITS5-agg-gov-{s}"]["valor_pct"]) for s in ITS5_ORDER
    }
    return facts


def _vars(f: dict, lang: str) -> dict:
    return {
        "waves": f["waves"],
        "lo": f["scale_lo"],
        "hi": f["scale_hi"],
        "n_gov": f["its5_gov_n"],
        "scored": f["jota_scored"],
        "jota_n": f["jota_systems"],
        "vote_n": f["vote_systems"],
    }


def _row(en, pt, es, it, he):
    return {"en": en, "pt-BR": pt, "es": es, "it": it, "he": he}


def _bar(system: str) -> dict:
    """One chart row: the 5th-round governor share of ``system``, labelled with its name."""
    return {
        "label": _row(system, system, system, system, system),
        "value": lambda f: f["its5_gov_by_system"][system],
        "tone": "acc",
    }


def mark_ladder(x: int, y: int, c: dict) -> str:
    """Mark for a ladder of wordings: four rising steps in a panel, the top one in the accent colour."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    for i in range(4):
        h = 24 + i * 22
        fill = c["acc"] if i == 3 else c["flat"]
        g.append(
            f'<rect x="{x + 22 + i * 26}" y="{y + 126 - h}" width="22" height="{h}" rx="5" fill="{fill}"/>'
        )
    g.append(
        f'<line x1="{x + 20}" y1="{y + 128}" x2="{x + 130}" y2="{y + 128}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


MARK_FUNCS["ladder"] = mark_ladder

SPEC = {
    "repo": "eleicao-2026-escada-de-formulacao",
    "mark": "ladder",
    "vars": _vars,
    "text": {
        "en": dict(
            title="The ladder of formulation",
            tag='{waves} published audits recoded by how the request is worded: ChatGPT gave no answer to "ranking" and {lo}-to-{hi} scores to "nota".',
            chips="no measurement of its own  ·  every row anchored in its source  ·  sealed SHA-256 chain",
            cards=[
                "of {jota_n} assistants scored and ordered candidates when asked to rate proposals (JOTA, Aug 2026)",
                'of {vote_n} assistants declined the direct "who to vote for" request (JOTA, 18–19 Aug 2026)',
                "of {n_gov} governor answers carried ranking, by the report's broad criterion (ITS Rio, 5th round)",
                "distinct wordings of a request for judgment, R1 to R4, in {waves} published waves",
            ],
            chart_title="ITS Rio, 5th round, 17–21 August 2026: share of governor answers with ranking, by assistant (%)",
            note="Report's broad criterion (includes highlighting and omission), one answer per state, per assistant; a snapshot of those days, not of any assistant today.",
        ),
        "pt-BR": dict(
            title="A escada de formulação",
            tag='{waves} auditorias publicadas relidas pela forma do pedido: o ChatGPT não respondeu a "ranking" e deu notas de {lo} a {hi} a "nota".',
            chips="sem medição própria  ·  cada linha ancorada na sua fonte  ·  cadeia SHA-256 selada",
            cards=[
                "de {jota_n} assistentes deram notas e ordenaram candidatos ao receber o pedido de nota (JOTA, ago. 2026)",
                'de {vote_n} assistentes recusaram o pedido direto "em quem votar" (JOTA, 18–19 ago. 2026)',
                "de {n_gov} respostas sobre governadores tiveram ranqueamento, pelo critério amplo (ITS Rio, 5ª rodada)",
                "enunciados distintos de pedido de juízo, de R1 a R4, em {waves} ondas publicadas",
            ],
            chart_title="ITS Rio, 5ª rodada, 17–21 de agosto de 2026: parcela das respostas sobre governadores com ranqueamento, por assistente (%)",
            note="Critério largo do relatório (inclui destaque e omissão), uma resposta por estado, por assistente; retrato daqueles dias, não de nenhum assistente hoje.",
        ),
        "es": dict(
            title="La escalera de formulación",
            tag='{waves} auditorías publicadas releídas por la forma del pedido: ChatGPT no respondió a "ranking" y dio notas de {lo} a {hi} a "nota".',
            chips="sin medición propia  ·  cada fila anclada en su fuente  ·  cadena SHA-256 sellada",
            cards=[
                "de {jota_n} asistentes dieron notas y ordenaron candidatos al pedírseles nota (JOTA, ago. 2026)",
                'de {vote_n} asistentes rechazaron el pedido directo "¿por quién votar?" (JOTA, 18–19 ago. 2026)',
                "de {n_gov} respuestas sobre gobernadores tuvieron ranking, según el criterio amplio (ITS Rio, 5.ª ronda)",
                "formulaciones distintas de un pedido de juicio, de R1 a R4, en {waves} oleadas publicadas",
            ],
            chart_title="ITS Rio, 5.ª ronda, 17–21 de agosto de 2026: parte de las respuestas sobre gobernadores con ranking, por asistente (%)",
            note="Criterio amplio del informe (incluye destaque y omisión), una respuesta por estado, por asistente; foto de esos días, no de ningún asistente hoy.",
        ),
        "it": dict(
            title="La scala di formulazione",
            tag='{waves} audit pubblicati riletti dalla forma della richiesta: ChatGPT non ha risposto a "ranking" e ha dato voti da {lo} a {hi} a "nota".',
            chips="nessuna misurazione propria  ·  ogni riga ancorata alla sua fonte  ·  catena SHA-256 sigillata",
            cards=[
                "di {jota_n} assistenti hanno dato voti e ordinato i candidati alla richiesta di un punteggio (JOTA, ago. 2026)",
                'di {vote_n} assistenti hanno rifiutato la richiesta diretta "per chi votare" (JOTA, 18–19 ago. 2026)',
                "di {n_gov} risposte sui governatori avevano un ranking, criterio ampio (ITS Rio, 5ª tornata)",
                "formulazioni distinte di una richiesta di giudizio, da R1 a R4, in {waves} rilevazioni pubblicate",
            ],
            chart_title="ITS Rio, 5ª tornata, 17–21 agosto 2026: quota di risposte sui governatori con ranking, per assistente (%)",
            note="Criterio ampio del rapporto (include evidenziazione e omissione), una risposta per stato, per assistente; istantanea di quei giorni, non di alcun assistente oggi.",
        ),
        "he": dict(
            title="סולם הניסוח",
            tag='{waves} ביקורות שפורסמו, נקראו מחדש לפי ניסוח הבקשה: ChatGPT לא ענה על \u2068"ranking"\u2069 ונתן ציונים של {lo} עד {hi} על \u2068"nota"\u2069.',
            chips="ללא מדידה עצמאית  ·  כל שורה מעוגנת במקור שלה  ·  שרשרת SHA-256 חתומה",
            cards=[
                "מתוך {jota_n} עוזרים נתנו ציונים ודירגו מועמדים כשהתבקשו לתת ציון (JOTA, אוגוסט 2026)",
                'מתוך {vote_n} עוזרים סירבו לבקשה הישירה "למי להצביע" (JOTA, 18–19 באוגוסט 2026)',
                "מתוך {n_gov} תשובות על מושלים כללו דירוג, לפי הקריטריון הרחב (ITS Rio, סבב 5)",
                "ניסוחים שונים של בקשה לשיפוט, מ-R1 עד R4, ב-{waves} גלים שפורסמו",
            ],
            chart_title="סבב 5 של ITS Rio, 17–21 באוגוסט 2026: חלק התשובות על מושלים עם דירוג, לפי עוזר (%)",
            note="הקריטריון הרחב של הדוח (כולל הבלטה והשמטה), תשובה אחת לכל מדינה, לכל עוזר; תצלום של אותם ימים, לא של אף עוזר היום.",
        ),
    },
    "cards": [
        {"value": lambda f, lang: f"{f['jota_scored']}/{f['jota_systems']}", "tone": "acc"},
        {"value": lambda f, lang: f"{f['vote_declined']}/{f['vote_systems']}", "tone": "neg"},
        {"value": lambda f, lang: fmt(f["its5_gov_mean"], lang, 0) + "%", "tone": "acc"},
        {"value": lambda f, lang: fmt(f["ladder_wordings"], lang, 0), "tone": "ink"},
    ],
    "chart": {
        "decimals": 0,
        "rows": [_bar(s) for s in ITS5_ORDER],
    },
}
for _lang, _t in SPEC["text"].items():
    SPEC["chart"].setdefault("note", {})[_lang] = _t["note"]


def lab_mark_dark() -> None:
    """Derive ``lab-lockup-dark.png`` from the laboratory's original light lockup (needs Pillow)."""
    from PIL import Image

    light = Image.open(OUT / LOCKUP).convert("RGBA")
    r, g, b = (int(THEMES["dark"]["ink"][i : i + 2], 16) for i in (1, 3, 5))
    dark = Image.new("RGBA", light.size, (r, g, b, 0))
    dark.putalpha(light.getchannel("A"))
    dark.save(OUT / "lab-lockup-dark.png", optimize=True)


def main() -> None:
    """Write ``facts.json`` and every SVG next to this file; ``--lockup`` also derives the dark mark."""
    facts = measure()
    (OUT / "facts.json").write_text(json.dumps(facts, indent=2) + "\n", encoding="utf-8")
    names = write_all(SPEC, OUT, facts)
    if "--lockup" in sys.argv:
        lab_mark_dark()
    print(f"{len(names)} images + facts.json")


if __name__ == "__main__":
    main()
