# سياسة إصدارات الاعتماديات — Dependency Versioning Policy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سياسة الإصدارات (DEP-005 — الخرج DEP-D05 · §7) |
| **معرف الوثيقة** | MVB-PH11.1.10-DEP-005 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## الغرض

توثيق حوكمة الإصدارات (§7) — Semver وحوكمة التحديث الفئوية وسياسة التثبيت — بالحرفية: **"لا تُحدد أرقام إصدارات نهائية قبل تنفيذ Compatibility Audit والتحقق من المتطلبات الرسمية"** — بجرد فعلي للنطاقات القائمة.

## النطاق

Semver · الحوكمة الفئوية · التثبيت · الجسد.

## التفاصيل التقنية

### 1) Semantic Versioning (§7.1)

MAJOR (قد تكسر التوافق) · MINOR (إضافة متوافقة غالباً) · PATCH (إصلاح متوافق غالباً) — والحرفية: **"لكن يجب عدم افتراض أن كل الحزم تلتزم بـ Semantic Versioning بصورة مثالية"** — فلذلك القفل (النسخ المحسومة) هو الواقع لا النطاق المعلن — والتمييز الحرفي §5.5: Range بpackage.json ≠ الحسم بالlockfile.

### 2) حوكمة التحديث بالفئة (§7.2 — الست)

| الفئة | السياسة |
|---|---|
| Critical Frameworks | Controlled Updates |
| Security Libraries | Priority Review |
| Development Tools | Scheduled Updates |
| UI Libraries | Compatibility Review |
| Database Drivers | Integration Testing |
| External SDKs | API Compatibility Review |

— والجسد يطبق النمط سلفاً: Django وDRF (Critical Frameworks — نطاقات ضيقة مجمدة) · psycopg (Database Driver — حي الاختبار 22 passed) · turbo/prettier/vitest (Development Tools).

### 3) سياسة التثبيت (§7.3 — الثمانية) والجسد المعتمد

المنظومة الأساسية (Node.js · pnpm · Python · Django · DRF · Next.js · React · PostgreSQL Driver) — والجسد يحددها فعلاً: **Node >=20.11.0** (engines + engine-strict=true) · **pnpm 9.15.9** (packageManager) · **Python 3.12** (CI) · **Django >=5.1,<5.3** · **DRF >=3.15,<3.17** · **psycopg >=3.2,<4** — والحرفية: **"لا تُحدد أرقام إصدارات نهائية قبل تنفيذ Compatibility Audit والتحقق من المتطلبات الرسمية"** — القائمة القائمة معتمدة-سلفاً بجرد فعلي (REP سلاسل المرحلة 10) — وأي رفع نطاق بقرار تغيير معتمد (Compatibility Review — §26: لا تحديثات).

### 4) الاستراتيجية المستهدفة

نطاقات semver ضيقة بالمفاصل + حسم كامل بالقفل نمطاً معتمداً — ورفع Major (Django 6 · Next 16...) يمر Controlled Updates + Architecture Review بقرار — والتحديثات الأمنية Priority Assessment (DEP-012).

## الاعتماديات

[lockfile-governance-policy.md](lockfile-governance-policy.md) — DEP-006 · [dependency-update-policy.md](dependency-update-policy.md) — DEP-012 · قرار ADR-11215.

## معايير القبول

AC-05 (تحديد Versioning Policy) — Semver والفئات والتثبيت بالحرفية.

## المراجع

- [../../../../package.json](../../../../package.json) — engines وpackageManager · [../../../../apps/backend/pyproject.toml](../../../../apps/backend/pyproject.toml) — النطاقات المجمدة · [../backend/python-runtime-specification.md](../backend/python-runtime-specification.md) — BE.
