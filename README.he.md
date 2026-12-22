<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-he-dark.svg">
  <img alt="JSON-LD-CARLOS-ULISSES-FLORES: הגרף ש-ulissesflores.com מפרסם על Carlos Ulisses Flores כולל 43 צמתים, ובהם צומת Person אחד עם 15 קישורי sameAs; הועתק ב-2026-12-22 ונבדק בסקריפט." src="assets/brand/banner-he-light.svg" width="100%">
</picture>

**הנתונים המובנים ש-ulissesflores.com מפרסם על Carlos Ulisses Flores, שמורים בעותק מתוארך שסקריפט יכול לבדוק: 43 צמתים, Person אחד, 15 קישורי `sameAs`.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · **עברית**

[![CI](https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES/actions/workflows/ci.yml)
![נתונים וטקסט: CC BY 4.0](https://img.shields.io/badge/data%20%26%20text-CC--BY--4.0-0f766e)
![קוד: MIT](https://img.shields.io/badge/code-MIT-0f766e)
![Python 3.12](https://img.shields.io/badge/python-3.12-0f766e)
![נלכד ב-2026-12-22](https://img.shields.io/badge/captured-2026--12--22-c2410c)

</div>

> [!IMPORTANT]
> **ממצא.** הגרף שפרסם האתר <https://ulissesflores.com/> ב-**2026-12-22 (08:35 UTC)** כולל **43 צמתים** (הערכים ברמה העליונה של
> `@graph`): Person אחד עם **20 תכונות**, **15 קישורי `sameAs`** ו-**13 ערכי `identifier`** (ביניהם ORCID ו-Lattes),
> הארגונים, ההסמכות, האוניברסיטאות ומשלחי היד שצומת ה־Person מצביע עליהם, וצמתי האתרים של הגרף.
> שלושה שדות פרטי קשר של ארגון הושמטו מהעותק; השאר הוא הגרף כפי שפורסם בדף, וה-SHA-256 של העותק רשום ב-`capture.json`.

> [!WARNING]
> **עותק מתוארך, לא הדף עצמו, ולא אישור לנכונות המידע.** האתר הוא המקור; העותק משקף את מצב הדף במועד הלכידה ועשוי
> להיות שונה מהגרסה הנוכחית של הדף. המאגר בודק את **הצורה** של הגרף וש**הגרף זהה לגרף שנלכד**. הוא אינו בודק שכל
> טענה נכונה או שכל כתובת עדיין עונה.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-he-dark.svg">
  <img alt="43 צמתים ברמה העליונה בגרף: אדם, ארגונים, הסמכות, אוניברסיטאות, משלחי יד ואתרים; 20 תכונות בצומת ה-Person היחיד; 15 קישורי sameAs מה-Person לפרופילים ולדפים במקומות אחרים; 3 שדות פרטי קשר של הארגון שהושמטו מהעותק הזה" src="assets/brand/cards-he-light.svg" width="100%">
</picture>

<div dir="rtl">

המאגר הזה אינו מלווה מאמר. המקור שלו הוא דף הבית של <https://ulissesflores.com/>, ומקטע ה-`application/ld+json` הראשון בו מכיל
גרף של schema.org: האדם, והארגונים, ההסמכות, משלחי היד והאתרים המתוארים סביבו.

## מה המאגר מספק

1. **עותק שאפשר לצטט ולהשוות.** `person.jsonld` הוא הגרף כפי שנלכד, מעוצב לקריאה, עם תאריך הלכידה ושני גיבובים
   ב-`capture.json`: האחד של המקטע כפי שפורסם והאחר של העותק.
2. **נתונים להבחנה בין ישויות במקום אחד.** המזהים (ORCID ו-Lattes מתוך 13), 15 קישורי `sameAs` ותכונות ההבחנה של הגרף עצמו, זמינים
   לתוכנות ללא צורך בחילוץ נתונים מדף האינטרנט.
3. **בדיקה שרצה ללא חיבור.** `scripts/validate.py` בודק את צורת הגרף ושהגרף זהה לגרף שנלכד, ו-`tests_readme/` בודק את המספרים
   בדף הזה מול הקובץ שממנו הם נקראים.

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-he-dark.svg">
  <img alt="הצמתים ברמה העליונה של הגרף לפי סוג ב-schema.org: WebSite 15, EducationalOccupationalCredential 9, CollegeOrUniversity 7, Organization 6, Occupation 3, Person 1, אחרים 2" src="assets/brand/chart-he-light.svg" width="100%">
</picture>

<div dir="rtl">

## כך זה עובד

</div>

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/validate-dark.gif">
  <img alt="הקלטת מסוף: python3 -I scripts/validate.py מדפיס OK ואת הגיבוב של הגרף; לאחר מכן בדיקות ה-README עוברות" src="assets/demo/validate-light.gif" width="760">
</picture>
</p>

<div dir="rtl">

## במבט מהיר

| | |
|---|---|
| מקור | המקטע הראשון של `application/ld+json` בדף הבית של https://ulissesflores.com/ |
| נלכד | 2026-12-22, 08:35 UTC |
| מחוץ לעותק | 3 שדות פרטי קשר של ארגון, רשומים עם הסיבה ב-`capture.json` |
| גרף | 43 צמתים, אחד מהם ה-Person |
| גיבוב | SHA-256 של הצורה הקנונית, ב-`capture.json` (`canonical_sha256`) |
| קוד | הספרייה התקנית של Python 3 בלבד |
| רישיון | נתונים וטקסט CC BY 4.0, קוד MIT |

## התחלה מהירה

</div>

```bash
git clone https://github.com/ulissesflores/JSON-LD-CARLOS-ULISSES-FLORES.git
cd JSON-LD-CARLOS-ULISSES-FLORES
python3 -I scripts/validate.py
python3 -I -m unittest discover -s tests_readme
```

<div dir="rtl">

הפלט הצפוי:

</div>

```text
NOTE plain http address kept as published: http://lattes.cnpq.br/6905246706890561
OK 985dcc02de2536cdcb9d76bd82c59bb05597879721066f3f1e7c5210e801965f
....................
----------------------------------------------------------------------
Ran 20 tests in 0.02s

OK
```

<div dir="rtl">

השורה `NOTE` אינה מעידה על תקלה: האתר עצמו מפרסם את הכתובת הזו עם `http` ללא הצפנה, והעותק שומר אותה כפי שפורסמה.

## תוצאות

**מה יש בגרף.** 43 הצמתים ברמה העליונה לפי סוג ב-schema.org
([`capture.json`](capture.json) ו-[`person.jsonld`](person.jsonld) הם הקלטים היחידים):

| סוג | צמתים | מה הם |
|---|---:|---|
| `WebSite` | 15 | רשומות אתר: דף הבית (מופיע פעמיים) והאתרים האחרים שהגרף מזכיר |
| `EducationalOccupationalCredential` | 9 | תארים ותוכניות לימוד (אחת מהן עדיין בתהליך), קורסי הרחבה, התמחות אחת והסמכות דיגיטליות |
| `CollegeOrUniversity` | 7 | המוסדות המעניקים את ההסמכות |
| `Organization` | 6 | רשומות מסוג `Organization` |
| `Occupation` | 3 | משלחי יד של ה-Person |
| `Person` | 1 | האדם שהאתר עוסק בו |
| אחרים | 2 | ארגון ממשלתי ושירות מקצועי |

**לאן ה-Person מצביע.** כל הפניית `@id` של ה-Person נפתרת לצומת בגרף (בדיקה מוודאת זאת).

| תכונה | ערכים | מצביעה על |
|---|---:|---|
| `sameAs` | 15 | פרופילים ודפים במקומות אחרים, ביניהם דף הבית |
| `identifier` | 13 | מזהים (ביניהם ORCID ו-Lattes) וציונים |
| `hasCredential` | 9 | צמתי הסמכה |
| `alumniOf` | 7 | צמתי אוניברסיטה |
| `memberOf` | 6 | צמתי ארגון |
| `affiliation` | 6 | צמתי ארגון |
| `hasOccupation` | 3 | צמתי משלח יד |
| `knowsAbout` | 21 | נושאים בטקסט פשוט |

הגרף אינו מצהיר על DOI ואינו מכיל רשימת פרסומים: הוא מזהה את האדם ואינו מקטלג יצירות.

## מה נטען ומה לא

| נטען (ונבדק) | לא נטען |
|---|---|
| הניתוח התחבירי של הקובץ מסתיים ללא שגיאה, ההקשר שלו הוא schema.org, בדיוק `Person` אחד מכיל את מזהה ה־ORCID 0000-0002-6034-7765 ואין שני צמתים ברמה העליונה החולקים `@id` | שטענה כלשהי בגרף נכונה: תארים, תאריכים, הסמכות, שיוכים |
| `person.jsonld` הוא הגרף המתועד ב-`capture.json`, לפי SHA-256 של הצורה הקנונית | שהעותק זהה לגרסה הנוכחית של הדף: האתר הוא המקור המוסמך |
| 3 שדות הקשר שהושארו בחוץ אינם בעותק ורשומים עם הסיבה | שהכתובות בגרף עונות: המאגר אינו פונה אליהן |
| המספרים הראשיים, שתי הטבלאות וטקסטי האיורים נקראים מהקובץ ונבדקים בידי `tests_readme/` | שכל התכונות הן מונחים תקפים של schema.org: אוצר המילים אינו מאומת |

## שלמות

אין חותם שלמות של עץ הקבצים ואין חותמת זמן של צד שלישי: המאגר קטן, והבדיקה ללא חיבור לרשת מבוססת על ערך הגיבוב של העותק ב-`capture.json`.

</div>

```bash
python3 -I scripts/validate.py       # מחשב מחדש את הגיבוב של person.jsonld ומשווה ל-capture.json
python3 -I -m unittest discover -s tests_readme   # מספרים, איורים, חמישה קובצי README, מבנה הגרף
```

<div dir="rtl">

- `canonical_sha256` הוא ה-SHA-256 של `person.jsonld` בצורה קנונית (`json.dumps` עם מפתחות ממוינים, מפרידים קומפקטיים ו-`ensure_ascii=False`, בקידוד UTF-8); המאמת מחשב אותו מחדש. זו המוסכמה של המאגר הזה, ולא קנוניזציה סטנדרטית של גרפי JSON-LD.
- `published_canonical_sha256` הוא אותו גיבוב של המקטע כפי שפורסם בדף בלכידה, לפני שהוסרו שלושת השדות. הוא רשום ואינו מאומת ללא חיבור: המקטע המקורי אינו במאגר.
- אם האתר משתנה, העותק מוחלף בלכידה חדשה: `person.jsonld` ו-`capture.json` מתעדכנים יחד, ו-`python3 scripts/validate.py --record <חותמת UTC>` כותב מחדש את תאריך הלכידה ואת גיבוב העותק (לא את השדות שהושמטו ולא את ערך הגיבוב של המקטע שפורסם במקור).

## מבנה

</div>

```text
person.jsonld          הגרף, מעוצב, בלי 3 השדות שרשומים ב-capture.json
capture.json           מקור, תאריך הלכידה, שדות שהושמטו והסיבה, שני הגיבובים
scripts/validate.py    הבדיקה שרצה ב-CI
tests_readme/          מוודא את עקביות המספרים בדף הזה, האיורים, חמשת קובצי ה-README והגרף
assets/brand/          באנר, כרטיסי ממצאים ותרשים שנוצרים בקוד מ-person.jsonld; סימן המעבדה
assets/demo/           הקלטת הרצת הבדיקה במסוף
docs/adr/              החלטות
docs/community/        מדריך לתרומה למאגר וקוד התנהגות בארבע שפות נוספות
.github/               CI, CodeQL, Scorecard, Dependabot, טפסים ל-issues ול-pull requests
```

<div dir="rtl">

## איך לתרום

תיקון עובדתי (עם המקור שלו), קישור שחדל לעבוד או מזהה חסר: פתחו issue. המדריך נמצא בקובץ [CONTRIBUTING.md](CONTRIBUTING.md), באנגלית, [português](docs/community/CONTRIBUTING.pt-BR.md), [español](docs/community/CONTRIBUTING.es.md),
[italiano](docs/community/CONTRIBUTING.it.md) [ועברית](docs/community/CONTRIBUTING.he.md). קוד ההתנהגות הוא
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). על חולשות אבטחה יש לדווח בערוץ הפרטי המתואר בקובץ [SECURITY.md](SECURITY.md).

## מי עומד מאחורי המאגר

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![אתר](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

<div dir="rtl">

## איך לצטט

עד להנפקת DOI, יש לצטט את המאגר, את הגרסה ואת הלכידה (התאריך והגיבוב שלה ב-`capture.json`):

</div>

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

<div dir="rtl">

מטא־נתונים בפורמט קריא למכונה: [`CITATION.cff`](CITATION.cff) (GitHub מציג כפתור "Cite this repository"),
[`codemeta.json`](codemeta.json) ו-[`.zenodo.json`](.zenodo.json). הלכידה מזוהה לפי הגיבוב ב-`capture.json`.

## רישיון

נתונים וטקסט: [CC BY 4.0](LICENSE). קוד (`scripts/`, `assets/brand/make_brand.py`, `tests_readme/`): [MIT](LICENSES/MIT.txt), כפי שכתוב בכותרת
של כל קובץ. סימן ה-Codex Hash Research Laboratory (`assets/brand/lab-lockup-*.png`) אינו מכוסה באף אחד משני הרישיונות;
ראו את [`NOTICE`](NOTICE).

## מקורות יסוד

- schema.org, `Person`: <https://schema.org/Person>
- JSON-LD 1.1, המלצת W3C (2020): <https://www.w3.org/TR/json-ld11/>
- רשומת ה-ORCID של Carlos Ulisses Flores: <https://orcid.org/0000-0002-6034-7765>

</div>
