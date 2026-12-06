# مواصفة Dockerfile الخلفية — Backend Dockerfile Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة Dockerfile الخلفية (CON-005 — الخرج CON-D05 · §5.2) |
| **معرف الوثيقة** | MVB-PH11.1.7-CON-005 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## الغرض

توثيق استراتيجية صورة الخلفية (§5.2) — المتطلبات العشرة ومرحلتي البناء — بجرد فعلي للـDockerfile المعلن المجمد وثقب فجواته (بلا تعديل — §23).

## النطاق

المتطلبات العشرة · المرحلتان · الفجوات · إدارة Migrations.

## التفاصيل التقنية

### 1) المتطلبات العشرة (§5.2 حرفياً) — مقابل الجسد

| # | المتطلب | الجسد القائم (backend.Dockerfile) |
|---|---|---|
| 1 | Python Runtime محدد بعد Compatibility Audit | منفذ جزئياً — python:3.12-slim متسق مع ci.yml 3.12 وBE-002 |
| 2 | Dependency Installation من ملف موحد | جزئي — pyproject.toml موحد · **بلا lockfile pip** (تقييم أدوات القفل بقرار) |
| 3 | Virtual Environment أو استراتيجية تثبيت واضحة | منفذ — تثبيت مباشر بالصورة (استراتيجية معلنة) |
| 4 | فصل Build Dependencies عن Runtime | **فجوة** — مرحلة واحدة |
| 5 | Non-Root Execution | **فجوة** — بلا USER |
| 6 | Environment-Based Configuration | منفذ — DJANGO_SETTINGS_MODULE عبر env بالcompose |
| 7 | عدم تضمين Database Credentials | **منفذ** — env_file + .dockerignore (**/.env) |
| 8 | عدم تشغيل Development Server في Production | **فجوة موثقة** — CMD `runserver` حرفياً ("الإنتاج: gunicorn/uvicorn" بالتعليق) |
| 9 | توفير Health Check مناسب | **فجوة** — بلا HEALTHCHECK بالصورة · /api/health/ بالتطبيق موجود |
| 10 | إدارة Django Migrations بشكل منفصل ومنضبط | منفذ جزئياً — `migrate --noinput` بأمر بدء compose منفصل عن الصورة |

### 2) مرحلتا البناء المقترحتان (§5.2)

**Stage 1: Builder** (Python Runtime · System Dependencies · Python Packages) → **Stage 2: Runtime** (Minimal Runtime Dependencies · Application Source · Non-Root User · Application Startup) — والتنفيذ بإعادة كتابة `infrastructure/docker/backend.Dockerfile` **بقرار معتمد** (§23).

### 3) الاستراتيجية المستهدفة

إنتاج: gunicorn (المرشح وفق التعليق الحرفي) + non-root + HEALTHCHECK يستهدف /api/health/ + فصل builder (تجميع الحزم) عن runtime — تطوير: الصورة القائمة نمطاً (runserver مقبول حصراً بالتطوير) — وتسمية مقترحة `govstack-nexus-api` (CON-013) — والتجميد كامل الآن.

### 4) حوكمة Migrations

الفصل المنضبط: الصورة لا تشغّل migrations ذاتياً — الأمر منفصل بcompose (`migrate --noinput` — جسد قائم) — متسق مع حوكمة DBE-011 (لا تعديل Migration مطبق) — والإنتاج: خطوة نشر مستقلة بقرارها.

## الاعتماديات

[frontend-dockerfile-specification.md](frontend-dockerfile-specification.md) · [health-check-specification.md](health-check-specification.md) — CON-010 · قرار ADR-11176.

## معايير القبول

AC-05 (تحديد استراتيجية Backend Image) — العشرة بالجسد والفجوات والمرحلتان.

## المراجع

- [../backend/python-runtime-specification.md](../backend/python-runtime-specification.md) — BE-002 · [../database/migration-governance.md](../database/migration-governance.md) — DBE-011.
