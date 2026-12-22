<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# איך לתרום

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md) · [Italiano](CONTRIBUTING.it.md) · **עברית**

תודה שהצצתם. המאגר הזה שומר עותק מתוארך של הנתונים המובנים (JSON-LD) ש-https://ulissesflores.com/ מפרסם על מחברו, וסקריפט שבודק את העותק.

## הבדיקה

```bash
python3 -I scripts/validate.py
```

היא חייבת להדפיס `OK`: הגרף נקרא בלי שגיאה, ההקשר הוא schema.org, יש בדיוק `Person` אחד עם ה-ORCID של המחבר, כל `@id` ייחודי, והגרף הוא זה שרשום ב-`capture.json`. בדיקת הסגנון היא `ruff format --check . && ruff check .`.

## כללים

1. **`person.jsonld` הוא עותק של מה שהאתר מפרסם.** לעולם אל תערכו אותו ביד; שלושת שדות הקשר ש-`capture.json` מפרט תחת `omitted` נשארים בחוץ. כדי לשנות עובדה, שנו את האתר, לכדו שוב את גוש ה-`application/ld+json` הראשון בדף הבית, החליפו את הקובץ והריצו `python3 -I scripts/validate.py --record <utc-time>`. פונקציונליות חדשה (סקריפט, בדיקת אימות, טבלה) מגיעה עם בדיקה ב-`tests_readme/` (`python3 -I -m unittest discover -s tests_readme`), שנוספה באותו pull request; ה-CI מריץ את הסוויטה בכל pull request.
2. **אין נתונים פרטיים.** רק מה שהאתר כבר מציג בפומבי; בלי נתיבים אישיים, אסימונים או כתובות דוא"ל פרטיות.

## ברוכים הבאים

תיקון עובדתי (ציינו את מקור העובדה), קישור שכבר לא עובד, מזהה או שפה חסרים, או כשל של הבדיקה בעותק לא משונה: פתחו issue פומבי.

## אבטחה

דווחו על פגיעויות באופן פרטי באמצעות הדיווח הפרטי של GitHub על פגיעויות; ראו `SECURITY.md`.

ההשתתפות כפופה ל[קוד ההתנהגות](../../CODE_OF_CONDUCT.md).
