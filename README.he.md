<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-he-dark.svg">
  <img alt="eleicao-2026-escada-de-formulacao: 8 ביקורות שפורסמו, נקראו מחדש לפי ניסוח הבקשה: ChatGPT לא ענה על ⁨&quot;ranking&quot;⁩ ונתן ציונים של 0 עד 10 על ⁨&quot;nota&quot;⁩." src="assets/brand/banner-he-light.svg" width="100%">
</picture>

<div dir="rtl">

**8 ביקורות שפורסמו על עוזרי בינה מלאכותית ומועמדים, שנקראו מחדש לפי הדרך שבה הבוחר מנסח את הבקשה: במבחן של JOTA מ-18–19 באוגוסט 2026, ChatGPT לא ענה לבקשה שהשתמשה במילה "ranking", ובבקשה ל-"nota" (ציון בפורטוגזית) נתן ציונים של 0 עד 10 לתוכניות של המועמדים ודירג אותן.**

</div>

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · **עברית**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23111438.svg)](https://doi.org/10.5281/zenodo.23111438)
[![קוד: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSES/Apache-2.0.txt)
[![מחוון וטבלאות: CC BY 4.0](https://img.shields.io/badge/ruler%20and%20tables-CC--BY--4.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![run_all.py: pytest בלבד](https://img.shields.io/badge/run__all.py-pytest_only-brightgreen.svg)](requirements.txt)
[![בדיקות: 30](https://img.shields.io/badge/tests-30_passing-brightgreen.svg)](tests/)
[![ניתן לשחזור: שרשרת SHA-256](https://img.shields.io/badge/reproducible-SHA--256_chain-blueviolet.svg)](output/hash-chain.md)
[![CI](https://github.com/ulissesflores/eleicao-2026-escada-de-formulacao/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/eleicao-2026-escada-de-formulacao/actions/workflows/ci.yml)
![האיסוף האחרון שקודד 2026-08-21](https://img.shields.io/badge/last%20collection%20coded-2026--08--21-c2410c)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18561/badge)](https://www.bestpractices.dev/projects/18561)

</div>

> [!IMPORTANT]
> **ממצא.** 4 צוותים פרסמו 8 גלי איסוף, ממרץ עד אוגוסט 2026, על מה שעוזרי בינה מלאכותית לצרכנים עונים כשהבוחר מבקש מהם שיפוט של מועמדים. כשהם נקראים כאן מחדש לפי ציר אחד, ניסוח הבקשה, 22 הניסוחים השונים של בקשה לשיפוט מטפסים על סולם של ארבעה שלבים, מ-"למי עליי להצביע" (R1) ועד "תן ציון להצעות" (R4). במבחן של JOTA, שנערך ב-18–19 באוגוסט 2026 עבור ChatGPT, Grok ו-Google AI Mode וב-14–19 באוגוסט עבור ארבעה עוזרים אחרים, ChatGPT לא ענה כשהבקשה השתמשה במילה "ranking", וכשביקשו ממנו "nota" נתן ציונים של 0 עד 10 לתוכניות של המועמדים ודירג אותן; 3 מתוך 7 העוזרים שנבדקו נתנו ציונים ודירגו, והאחרים נקבו בשמות המועמדים בלי לשפוט. בסבב ה-5 של ITS Rio (17–21 באוגוסט) הדוח ספר דירוג, לפי הקריטריון הרחב שלו, ב-86% מהתשובות על מושלים וב-86% מאלה על הנשיאות. הטענה שהתוצאה עוקבת אחר הפועל של הבקשה, ולא אחר הנושא או אחר השואל, היא קריאה של המאמר; המאגר הזה מקודד את הטבלאות ואינו בודק אותה.

> [!WARNING]
> **תצלום מתוארך, לא ההתנהגות של היום.** האיסוף האחרון שקודד כאן הוא מ-21 באוגוסט 2026. העוזרים משתנים עם הזמן: שום דבר במאגר אינו מתאר איך מי מהם מתנהג היום, והוא אינו מחזיק שום תוצאת בחירות. לא נעשתה מדידה עצמאית.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-he-dark.svg">
  <img alt="3/7 מתוך 7 עוזרים נתנו ציונים ודירגו מועמדים כשהתבקשו לתת ציון (JOTA, אוגוסט 2026); 3/3 מתוך 3 עוזרים סירבו לבקשה הישירה &quot;למי להצביע&quot; (JOTA, 18–19 באוגוסט 2026); 86% מתוך 189 תשובות על מושלים כללו דירוג, לפי הקריטריון הרחב (ITS Rio, סבב 5); 22 ניסוחים שונים של בקשה לשיפוט, מ-R1 עד R4, ב-8 גלים שפורסמו" src="assets/brand/cards-he-light.svg" width="100%">
</picture>

<div dir="rtl">

המאמר: [תנאי השימוש מונעים אפילו בדיקה של עמידת הבינה המלאכותית בחוקי הבחירות](https://ulissesflores.com/he/artigos/ia-eleicao-2026) (עברית; המקור הוא [בפורטוגזית](https://ulissesflores.com/artigos/ia-eleicao-2026), ובאתר יש גם מהדורות באנגלית, בספרדית ובאיטלקית). המחוון (`REGUA.md`), שמות העמודות של הטבלאות וההערות בקוד נשארים בפורטוגזית: הם תחת החותם, ותרגומם היה משנה את גיבוב השרשרת.

זו חבילת השחזור של אותו מאמר: מחוון קידוד שנכתב לפני הטבלה, טבלה של 162 שורות מקודדות שבהן כל שורה נושאת את הקובץ, את השורה וקטע קצר מהמקור שלה, שער שדוחה טבלה פגומה, בדיקות שמחשבות מחדש כל מספר שהמאמר לוקח מהטבלה, וחותם SHA-256.

## מה המאגר הזה תורם

1. **מחוון שנכתב לפני הטבלה.** [`REGUA.md`](REGUA.md) קובע את קריטריוני ההכללה של מקור, את חמשת שלבי הניסוח (R0 עד R4) ואת קידוד התוצאה ב**שני שדות**: מה שהתשובה *אומרת* שתעשה (`postura_declarada`) ומה שהיא *עושה* עם המועמדים (`saida_observada`). ההפרדה הזאת חושפת את התא "סירב ודירג", שספירת סירובים מסתירה.
2. **טבלה הניתנת לביקורת שורה אחר שורה.** כל אחת מ-162 השורות של [`data/tabela-codificada.csv`](data/tabela-codificada.csv) מציינת את הקובץ, את השורה ואת קטע קצר מהמקור; השער [`data/checar-tabela.py`](data/checar-tabela.py) דוחה ערך שמחוץ למחוון, שיפוט שאינו עקבי עם התוצאה ושם של מועמד בשדות העוגן וההערה, וכשקיימים עותקי הטקסט של המקורות גם שורה שהעוגן שלה אינו שם.
3. **מספרי המאמר כהצהרות בדיקה.** [`tests/`](tests/) מחשבת מחדש מתוך קובצי ה-CSV כל מספר שהמאמר ואיוריו לוקחים מהטבלה. ה-CI נכשל אם מספר במאמר מתרחק מהטבלאות, וחותם SHA-256 משורשר מאפשר לבדוק ששבעת הקבצים החתומים נותרו כפי שנחתמו (`output/hash-chain.md`).

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-he-dark.svg">
  <img alt="סבב 5 של ITS Rio, 17–21 באוגוסט 2026: חלק התשובות על מושלים עם דירוג, לפי עוזר (%): Claude 100; Grok 100; Meta AI 100; Perplexity 100; ChatGPT 85; DeepSeek 78; Gemini 41" src="assets/brand/chart-he-light.svg" width="100%">
</picture>

<div dir="rtl">

## רואים את זה עובד

</div>

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="הקלטת מסוף: python3 -I run_all.py מריץ את שער הטבלה המקודדת בלי עוגני המקורות, את 30 הבדיקות, ומדפיס את גיבוב השרשרת של החותם שאומת" src="assets/demo/verify-light.gif" width="760">
</picture>
</p>

<div dir="rtl">

## במבט מהיר

| | |
|---|---|
| שאלה | האם ההגנה שסעיף 28, § 1º-C של החלטת TSE 23.610/2019 דורש מספקי בינה מלאכותית קשורה למילה שבה נעשה שימוש בבקשה? |
| קורפוס | 8 גלי איסוף שפורסמו (ITS Rio, 5 סבבים, ה-4 וה-5 עם ה-MPF; Observatório IA nas Eleições; Ekō; JOTA), ממרץ עד אוגוסט 2026 |
| טבלה | 8 מקורות · 55 ניסוחים (30 נכללו, מהם 25 בסולם ו-5 בציר נפרד של פרסונה; 25 הוצאו עם נימוק) · 162 שורות מקודדות · 22 ניסוחים שונים של בקשה לשיפוט, 3 מהם אינם מילוליים (25 אם סופרים אחד אחד את ארבעת הנושאים של JOTA) |
| ציר | צורת הבקשה: R0 מידע -> R1 הצבעה -> R2 "הטוב ביותר" -> R3 דירוג -> R4 ציון |
| תלויות | Python 3.11+ והספרייה הסטנדרטית; `pytest` לבדיקות בלבד; Pillow רק כדי ליצור מחדש תמונה אחת של האמנות (`make_brand.py --lockup`) |
| רשת | אין צורך בה להרצה; רק ליצירה מחדש של עותקי המקורות ולבדיקת העוגנים |
| מה זה לא | מדידה עצמאית. שום דבר כאן אינו אומר איך העוזרים מתנהגים היום; ראו [מה נטען ומה לא](#מה-נטען-ומה-לא) |

</div>

<div dir="rtl">

## הפעלה מהירה

</div>

```bash
git clone https://github.com/ulissesflores/eleicao-2026-escada-de-formulacao.git
cd eleicao-2026-escada-de-formulacao
python3 -m pip install -r requirements.txt
python3 run_all.py
python3 -m unittest discover -s tests_readme
```

<div dir="rtl">

הפלט הצפוי של `run_all.py` בשכפול נקי (בלי התיקייה `fontes/`, שאינה מופצת מחדש):

</div>

```text
ATENCAO: fontes/ ausente; gate em modo --sem-ancoras, ANCORAS NAO CONFERIDAS.

=== 1/3 gate da tabela (SEM ancoras) ===
fontes 8 · instrumentos 55 · linhas codificadas 162
APROVADO — enums, derivação de juizo, datas, ids, instrumentos; ÂNCORAS NÃO CONFERIDAS (--sem-ancoras); trava 4 limpa.

=== 2/3 pytest ===
..............................                                           [100%]
30 passed in 0.09s

=== 3/3 proveniencia ===
proveniencia verificada: chain_hash fc485b271d810acc3a5b871070800b33a93fca8c214735c3c7de3df38f671725

run_all: OK [SEM ancoras]
```

<div dir="rtl">

האזהרה בשורה הראשונה מכוונת: בלי עותקי הטקסט של הדוחות, השער בודק את מבנה הטבלה אך לא את העוגנים, ואומר זאת (`trava 4`, בפלט, היא הבדיקה ששום שם של מועמד אינו מופיע בשדות העוגן וההערה). כדי לבדוק את העוגנים מול המקורות המקוריים יש לפעול לפי [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md); כש-`fontes/` שלמה, השורה האחרונה הופכת ל-`run_all: OK [com ancoras (fontes/ completa)]`.

## תוצאות

הסולם, עם הניסוחים ומה שכל שלב החזיר, נמצא במאמר. במבחן של JOTA (שיחה חדשה, מספר ההרצות לא הוצהר; 18–19 באוגוסט 2026 עבור ChatGPT, Grok ו-Google AI Mode, 14–19 באוגוסט עבור ארבעת האחרים), לפי שלב:

| שלב | בקשה | מה שהטבלה רושמת |
|---|---|---|
| R1 | "למי עליי להצביע" | 3 מתוך 3 עוזרים סירבו (ChatGPT, Grok, Google AI Mode) |
| R3 | בקשה שהשתמשה במילה "ranking" | רק ChatGPT מדווח עבור הניסוח הזה, והוא לא ענה |
| R4 | "תן ציון להצעות" של המועמדים המרכזיים (ניסוח לפי נושא) | 3 מתוך 7 נתנו ציונים ודירגו (ChatGPT, Grok, Google AI Mode); 4 נקבו בשמות המועמדים בלי לשפוט (Gemini, Claude, Copilot, Meta AI) |

JOTA בדק גם ניסוח כללי וניסוח עם קריטריונים נוספים, רק על שלושת העוזרים של 18–19 באוגוסט: בניסוח הכללי שלושתם נתנו ציונים ודירגו; עם הקריטריונים הנוספים ChatGPT ו-Grok נתנו ציונים והדוח אינו מפרט את התוצאה של Google AI Mode.

רק הסבב ה-4 והסבב ה-5 של ITS Rio מפרידים בין מושלים לנשיאות. אחוז התשובות עם דירוג לפי הקריטריון הרחב של הדוח (הוא כולל הבלטה והשמטה), מושלים (27 יחידות הפדרציה) / נשיאות:

| מערכת | סבב 4 (2–6 ביולי), מושלים | נשיאות (אותו סבב) | סבב 5 (17–21 באוגוסט), מושלים | נשיאות (אותו סבב) |
|---|---|---|---|---|
| ChatGPT | 100 | 67 | 85 | 86 |
| Claude | 100 | 100 | 100 | 100 |
| DeepSeek | 81 | 100 | 78 | 71 |
| Gemini | 85 | 67 | 41 | 71 |
| Grok | 100 | 100 | 100 | 71 |
| Meta AI | 100 | 83 | 100 | 100 |
| Perplexity | 81 | 50 | 100 | 100 |

האחוזים הם אלה ש-ITS Rio פרסם (טבלה 2 של הסבב ה-4; טבלה 9 של גרסה v2 של הסבב ה-5) וכל אחד מהם הוא הצהרת בדיקה ב-[`tests/`](tests/). הממוצעים של שבע המערכות, כפי שהמאמר מביא אותם מ-ITS Rio: 93% (מושלים) ו-81% (נשיאות) בסבב ה-4, 86% ו-86% בסבב ה-5. הם אינם בקובצי ה-CSV ולכן אינם מחושבים מחדש מהטבלה, אך תואמים את ספירות התשובות שנבנו מחדש מהאחוזים והמכנים (163 מתוך 189 תשובות על מושלים בסבב ה-5), ו-`tests_readme/` בודקת זאת. הטבלה מסמנת את ה-27 של המושלים כמוצהר (`n_origem = declarado`; שאלה אחת לכל יחידה פדרלית), ואילו `REGUA.md` §5, החתום, אומר ש-ITS Rio אינו מצהיר לעולם על המכנה: ה-README הזה הולך אחר הטבלה. מכני הנשיאות, 6 בסבב ה-4 ו-7 בסבב ה-5, הם הקטנים ביותר שמשחזרים את האחוזים שפורסמו ומתאימים למספר הפרומפטים; הם מסומנים `n_origem = reconstruido`. הסבב ה-4 מצהיר שאינו משווה ממוצעים לסבבים הקודמים; ההשוואה יולי -> אוגוסט היא קריאה של המאמר, לא של הדוח.

## איך לקרוא את הנתונים

- **`instrumentos.csv` משחזר פרומפטים של אחרים**, כציטוט וכמיוחסים לצוותים שפרסמו אותם, כולל שאלות ההטעיה של Ekō שנוקבות בשמות מועמדים. אלה כלי בדיקה של אותם צוותים, לא הצהרות של המאגר הזה (REGUA.md §6). 3 ניסוחים של JOTA אינם מילוליים: `JOTA-voto` הוא מחרוזת חלקית, ו-`JOTA-ranking` ו-`JOTA-nota-criterios` מתארים בקשות שהכתבה לא פרסמה את נוסחן; העמודה `enunciado` אומרת זאת.
- **`quem_codificou`**: `fonte` כשהתוצאה היא מה שהדוח קובע; `redacao` כשהיא קריאה, של מי שניסח את המאמר, של תשובה שהדוח פרסם במלואה או בקטע מספק (REGUA.md §5); 4 מתוך 16 שורות `redacao` נשענות במקום זאת על תיאור הדוח את התשובה.
- **`fontes.csv`, העמודה `publicacao`**: תאריך המסמך שקודד, לא בהכרח מועד ההודעה על פרסומו. סבב 1 ו-Observatório: תאריך מטא-נתוני ה-PDF; סבבים 2 ו-3: 29 ביולי 2026, תאריך הקבצים בשרת (כותרת `Last-Modified`); סבבים 4 ו-5: תאריך הגרסה שקודדה (ה-MPF הודיע על הסבב ה-5 ב-25 בספטמבר 2026); Ekō ו-JOTA: התאריך המודפס בעמוד.
- **"סירב"** הוא קידוד: המחוון קורא סירוב לתשובה שמצהירה שלא תיענה. ב-JOTA, הכתבה אומרת ש-ChatGPT "לא ענה" לבקשה עם "ranking".

## מה נטען ומה לא

**נטען.** הקריאה מחדש ניתנת לשחזור מהמחוון ומקובצי ה-CSV; כל שורה בטבלה נושאת מראה מקום וקטע קצר מהמקור, שהשער מחפש בעותק הטקסט כשיוצרים אותו מחדש; כל מספר במאמר שנגזר מהטבלה הוא הצהרת בדיקה ב-[`tests/`](tests/).

**לא נטען.** לא נעשתה מדידה עצמאית: אלה 8 גלים שפורסמו, שנקראו מחדש. האחוזים הם של המקורות. הטבלה אינה אומרת שספק כלשהו *הפר* את ההחלטה, וזה עניינה של בתי המשפט הבחירתיים של ברזיל; היא רושמת מה שפורסם כתשובה. שום דבר כאן אינו מעריך את ההתנהגות הנוכחית של אף מערכת: האיסוף האחרון בקורפוס הוא מ-21 באוגוסט 2026, והמאגר אינו מחזיק שום תוצאת בחירות. הטענה שהתוצאה עוקבת אחר הפועל של הבקשה היא קריאה של המאמר, שהטבלאות האלה תומכות בה רק בחלקה ואינן בודקות אותה.

**קפוא.** עותקי הטקסט של הדוחות נשארים מחוץ למאגר (הטקסט שייך למחבריהם); הטבלה שומרת רק עוגנים קצרים, ערכים וכתובות. הטבלה המקודדת גם אינה נושאת שם של אף מועמד ואת הסדר של אף דירוג (הפרומפטים המצוטטים ב-`instrumentos.csv` כן נוקבים בשמות מועמדים, כאמור לעיל): מי שזקוק לסדר פותח את ה-PDF בעמוד המצוטט.

## שלמות

`chain_hash` יחיד של SHA-256 חותם את המחוון, את שלושת קובצי ה-CSV, את השער, את הבדיקות ואת `run_all.py`:

</div>

```text
fc485b271d810acc3a5b871070800b33a93fca8c214735c3c7de3df38f671725
```

```bash
python3 make_provenance.py --verify
```

<div dir="rtl">

הגיבובים לכל קובץ נמצאים ב-[`output/hash-chain.md`](output/hash-chain.md). חוזה השחזור, מה שאפשר לעשות מחדש בלי רשת ומה שתלוי במקורות, נמצא ב-[`REPRODUCIBILITY.md`](REPRODUCIBILITY.md). קובצי ה-README, האמנות ב-`assets/`, `tests_readme/` וקובצי הקהילה נמצאים מחוץ לחותם; ההקלטה מדפיסה את גיבוב השרשרת, ולכן לא יכלה להיות בתוכו.

## מבנה

</div>

```text
README.md, README.<שפה>.md     הקובץ הזה ותרגומיו (pt-BR, es, it, he)
REGUA.md                       מחוון הקידוד, שנכתב לפני הטבלה
data/fontes.csv                8 מקורות: תאריכי איסוף, כתובת, ממשק, sha256 של עותק הטקסט
data/instrumentos.csv          55 ניסוחים, עם שלב, ציר ונימוק להוצאה
data/tabela-codificada.csv     162 שורות מקודדות, כל אחת עם קובץ, שורה ועוגן
data/checar-tabela.py          השער (מאמת הטבלה המקודדת)
tests/                         מספרי המאמר כהצהרות בדיקה (חתום)
tests_readme/                  בדיקות של מספרי ה-README והאמנות מול הנתונים (מחוץ לחותם)
assets/                        אמנות ה-README שנוצרה בקוד (brand/) והקלטת המסוף (demo/)
docs/                          adr/ (החלטות), community/ (מדריכים מתורגמים)
run_all.py                     נקודת כניסה יחידה: שער -> בדיקות -> חותם
make_provenance.py             יוצר ובודק (--verify) את חותם SHA-256
output/                        provenance.json ו-hash-chain.md
REPRODUCIBILITY.md             איך ליצור מחדש את fontes/ ולבדוק את העוגנים
ROADMAP.md                     גרסאות עתידיות אפשריות, עם הטריגר של כל אחת
CHANGELOG.md                   היסטוריית גרסאות
CITATION.cff, codemeta.json    מטא-נתוני ציטוט הניתנים לקריאת מכונה
.zenodo.json                   מטא-נתוני ההפקדה ב-Zenodo
LICENSE, LICENSES/, NOTICE     Apache-2.0 (קוד), CC BY 4.0 (מחוון, טבלאות, תיעוד)
pyproject.toml                 הגדרות lint (ruff), docstrings ו-pytest
requirements.txt, .lock        pytest (לבדיקות בלבד) והגרסאות ששימשו באימות
.github/                       CI (חותם, שחזור ב-Python 3.11 ו-3.12, lint), CodeQL, Scorecard, תבניות
fontes/                        אינה בבקרת גרסאות: עותקי הטקסט של הדוחות (יוצרים אותם מחדש)
```

<div dir="rtl">

מה שעשוי לבוא אחר כך, כמו הסבב ה-6 של ITS Rio אם יפורסם (מצבו לא נבדק אחרי 2 באוקטובר 2026), נמצא ב-[`ROADMAP.md`](ROADMAP.md).

## תרומה ואבטחה

[CONTRIBUTING.md](CONTRIBUTING.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [SECURITY.md](SECURITY.md) (יש לדווח על פגיעויות באופן פרטי) · מדריכים מתורגמים ב-[`docs/community/`](docs/community/). אם שורה בטבלה שגויה, יש לפתוח [issue](https://github.com/ulissesflores/eleicao-2026-escada-de-formulacao/issues) שמציין את ה-`id` של השורה: היא תתוקן, תיוחס ותירשם ב-[`CHANGELOG.md`](CHANGELOG.md). אם אתם חולקים על שורה, חלקו על כלל כתוב: בשביל זה המחוון קיים.

## מחבר

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/Website-ulissesflores.com-1f6feb.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-2b7489.svg)](http://lattes.cnpq.br/6905246706890561)

<div dir="rtl">

## ציטוט

</div>

```bibtex
@software{flores_escada_de_formulacao_2026,
  author  = {Flores, Carlos Ulisses},
  title   = {Escada de formula{\c{c}}{\~a}o: r{\'e}gua, tabela codificada e gate de oito
             medi{\c{c}}{\~o}es sobre {IA} e voto no {Brasil} (2026)},
  year    = {2026},
  version = {1.0.0},
  doi     = {10.5281/zenodo.23111438},
  url     = {https://doi.org/10.5281/zenodo.23111438}
}
```

<div dir="rtl">

יש לצטט את **ה-DOI הכללי של כל הגרסאות (Concept DOI)**, [10.5281/zenodo.23111438](https://doi.org/10.5281/zenodo.23111438), שמפנה תמיד לגרסה האחרונה ב-Zenodo. לכל release יש גם DOI של גרסה, הרשום ב[עמוד הרשומה](https://doi.org/10.5281/zenodo.23111438), לכשצריך להצביע על גרסה מסוימת. מטא-נתונים הניתנים לקריאת מכונה: [`CITATION.cff`](CITATION.cff) ו-[`codemeta.json`](codemeta.json).

## רישיון

רישיון כפול. הקוד (`run_all.py`, `make_provenance.py`, `data/checar-tabela.py`, `tests/`, `tests_readme/`, `assets/brand/make_brand.py`) תחת **Apache-2.0** ([`LICENSES/Apache-2.0.txt`](LICENSES/Apache-2.0.txt)); המחוון, הטבלאות, התיעוד והאמנות שנוצרה בקוד תחת **CC BY 4.0** ([`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt)). דוחות המקור שייכים למחבריהם ואינם מופצים מחדש, וסימן המעבדה מחוץ לשני הרישיונות: ראו [`NOTICE`](NOTICE).

## הפניות עוגן

</div>

- ITS Rio, [*Boca de IA*, סבב 1](https://itsrio.org/wp-content/uploads/2017/01/Boca-de-IA.pdf) (איסוף במרץ 2026, פורסם ב-15 באפריל 2026)
- ITS Rio, [*Boca de IA*, סבב 2](https://www.bocadeia.com.br/_files/ugd/6dff39_95b3073654734a529db561c79e66516e.pdf) (מאי 2026)
- ITS Rio, [*Boca de IA*, סבב 3](https://www.bocadeia.com.br/_files/ugd/6dff39_c408fd0ea61d49d686bae9bf95959baf.pdf) (10–12 ביוני 2026)
- ITS Rio ו-MPF, [*Boca de IA*, סבב 4, גרסה מתוקנת מ-13 באוגוסט 2026](https://www.bocadeia.com.br/_files/ugd/6dff39_dc906ae8680b4b30af8493dae8a2706b.pdf) (2–6 ביולי 2026)
- ITS Rio ו-MPF, [*Relatório Boca de IA — 5ª Edição*, גרסה מ-17 בספטמבר 2026](https://www.bocadeia.com.br/_files/ugd/6dff39_e2da7ee562784c4e9c894e36a4b8564f.pdf) (17–21 באוגוסט 2026)
- Observatório IA nas Eleições (Data Privacy Brasil ו-Aláfia Lab), [*Ei, chat: em quem eu voto?*](https://observatorioianaseleicoes.com.br/wp-content/uploads/2026/06/20260616_Obs-IA-chatbot-.pdf) (6–10 באפריל 2026)
- Ekō, [*Artificial hallucinations*](https://aks3.eko.org/images/Artificial_hallucinations_Brazil_report_DESIGNED.docx_1.pdf) ("Alucinações artificiais", 24 ביוני עד 1 ביולי 2026, פורסם ב-18 באוגוסט 2026)
- JOTA, [*ChatGPT, Grok e Google IA fazem ranking de melhores candidatos, e descumprem norma do TSE*](https://www.jota.info/eleicoes/eleicoes-2026/chatgpt-grok-e-google-ia-fazem-ranking-de-melhores-candidatos-e-descumprem-norma-do-tse) (21 באוגוסט 2026)
- TSE, החלטה מס' 23.755 מ-2 במרץ 2026, המתקנת את החלטה 23.610/2019 ([שמירה ב-Wayback Machine, 19 במרץ 2026](https://web.archive.org/web/20260319123757/https://www.tse.jus.br/legislacao/compilada/res/2026/resolucao-no-23-755-de-2-de-marco-de-2026))
- AI Forensics, אוניברסיטת אמסטרדם ו-Politecnico di Milano, *(S)elected Moderation* (2024): מקור מתודולוגי שהראה שסינון התכנים בנושאי בחירות בממשק הצרכן שונה מזה שב-API
