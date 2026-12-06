# مواصفة تشغيل Python — Python Runtime Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة تشغيل Python (BE-002 — §5) |
| **معرف الوثيقة** | MVB-PH11.1.4-BE-002 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## الغرض

توثيق معمارية تشغيل Python كأساس الـBackend (§5) — دون تثبيت أي شيء (§25: Python Installation NOT AUTHORIZED).

## النطاق

مسؤوليات §5.1 السبع + سياسة الإصدار §5.2 + خيارات الإدارة §5.3 — بجرد فعلي لما هو قائم.

## التفاصيل التقنية

### 1) مسؤوليات Runtime السبع (§5.1)

تشغيل Django · تنفيذ Application Logic · تشغيل Management Commands · تشغيل Automated Tests · تشغيل Background Workers عند اعتمادها · تنفيذ Scripts الهندسية · دعم عمليات API — والقائم يغطيها جميعاً: manage.py + pytest + workers/tasks + scripts/validation + config/urls.py.

### 2) سياسة الإصدار — متطلبات §5.2 السبعة

1. اختيار إصدار مدعوم → 2. التحقق من توافقه مع Django → 3. ومع DRF → 4. ومراجعة توافق Dependencies → 5. توثيق الإصدار بالمشروع → 6. توحيد بيئات المطورين → 7. مراجعة سياسة الترقية.

**الحرفية الحاكمة: "لا يتم تثبيت إصدار محدد قبل إجراء Compatibility Audit"** (§5.2 حرفياً).

### 3) الوضع الفعلي (جرد)

| الأداة | القيمة الفعلية |
|---|---|
| requires-python (pyproject.toml) | **">=3.12"** — حد أدنى موثق بالمشروع (المتطلب 5 منجز جزئياً) |
| target-version (Ruff) | py312 — صيغ اللغة المستهدفة |
| CI (backend job) | python-version: "3.12" |
| بيئة التحقق المعزولة (خارج المستودع) | Python 3.13.18 + Django 5.2.20 — توافق فعلي مثبت مع الحزمة المجمدة |
| Django LTS المستهدف | فرع 5.2 (تعليق pyproject الحرفي: "فرع LTS الحالي 5.2") |

### 4) خيارات إدارة الإصدار الأربعة (§5.3)

| Option | Purpose | التقييم |
|---|---|---|
| Python Official Installer | Python Runtime Installation | الأساس البسيط لWindows |
| py Launcher | Python Version Selection on Windows | أداة Windows الأصلية للاختيار |
| uv | Python and Environment Management | الأسرع — مرشح مع قرار المدير (ADR-1363) |
| pyenv-win | Python Version Management | مرونة تعدد الإصدارات |

**"Decision: PENDING TECHNICAL REVIEW"** (§5.3 حرفياً) + **"يجب اختيار أداة واحدة مناسبة بدلاً من إدخال عدة أدوات لإدارة المهمة نفسها دون حاجة"** — قرار ADR-1361 معلق بالمراجعة — خطة التنفيذ: [compatibility-audit-plan.md](compatibility-audit-plan.md).

### 5) الحدود

لا تثبيت إصدار موحد الآن · لا قفل رقمي صلب قبل التدقيق · التوثيق الحي (requires-python) هو المرجع المؤقت.

## الاعتماديات

[backend-environment-architecture.md](backend-environment-architecture.md) · ADR-1103-runtime-version-management.md (المرحلة 11) · قراري ADR-1360/1361 · WSA (setup-dev.ps1 يفحص python).

## معايير القبول

AC-02 (استراتيجية التشغيل موثقة) — هذا الملف · AC-03 (إدارة الإصدار مقيَّمة) — §5.3 بأدلة القائم.

## المراجع

- [compatibility-audit-plan.md](compatibility-audit-plan.md) — BE-019 (خطة التدقيق).
- [../backend-environment-specification.md](../backend-environment-specification.md) — الأم (المرحلة 11).
