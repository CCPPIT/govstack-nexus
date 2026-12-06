# مواصفة تحميل التكوين — Configuration Loading Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة التحميل (CFG-007 — الخرج CFG-D07 · §11.1) |
| **معرف الوثيقة** | MVB-PH11.1.9-CFG-007 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## الغرض

توثيق عملية التحميل الثمانية (§11.1) — من بدء التطبيق إلى الجاهزية — بجرد فعلي لمسار Django القائم.

## النطاق

المسار الثماني · الجسد · الحدود.

## التفاصيل التقنية

### 1) عملية التحميل (§11.1 — الثمانية الحرفية)

Application Startup → Load Defaults → Load Environment Configuration → Retrieve Required Secrets → Validate Schema → Validate Dependencies → Build Settings Object → Application Ready — والحرفية الضمنية: الأسرار مرحلة مستقلة (Retrieve) بعد تحميل البيئة — والتحقق مرحلتان (Schema ثم Dependencies) قبل بناء الكائن النهائي.

### 2) الجسد الفعلي (مسار Django القائم)

Application Startup (manage.py/runserver عبر DJANGO_SETTINGS_MODULE) → Load Defaults (base.py — "الأساس فارغ بأمان") → Load Environment (settings البيئة + python-dotenv/env_file) → Retrieve Secrets (os.environ — production يرفض غياب [مطلوب] عند البدء فعلاً) → Validate Schema (قيم التحقق المدمجة) → Validate Dependencies (اتصال القاعدة بالتشغيل) → Settings Object (الوحدة الموحدة) → Ready — والمسار يوفي الثمانية نمطاً — وأتمتة الاعتماديات (Checklist محققة) بقرار.

### 3) حدود التحميل

لا محمّل مخصص جديد (§24: تعديل Django Settings محظور) — وDocker/env_file يحمّل التشغيلياً بلا تغيير — والامتداد (أداة تحقق مستقلة قبل البدء — dev:check السلفية) بقرار ADR-11203/ADR-11189 (سلف LDW).

## الاعتماديات

[configuration-validation-rules.md](configuration-validation-rules.md) — CFG-008 · [configuration-precedence-policy.md](configuration-precedence-policy.md) — CFG-009 · [../backend/configuration-specification.md](../backend/configuration-specification.md) — BE-009 · قرار ADR-11203.

## معايير القبول

AC-08 (تحديد Configuration Loading) — الثمانية بالجسد.

## المراجع

- [../containers/environment-configuration-strategy.md](../containers/environment-configuration-strategy.md) — CON-008 (الفصل الرباعي السلفي) · [../workflow/environment-validation-design.md](../workflow/environment-validation-design.md) — LDW-004.
