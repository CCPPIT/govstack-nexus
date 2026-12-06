# معيار توثيق التكوين — Configuration Documentation Standard

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معيار التوثيق (CFG-014 — الخرج CFG-D14 · §9 و§18 و§19) |
| **معرف الوثيقة** | MVB-PH11.1.9-CFG-014 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## الغرض

توثيق معيار توثيق المتغيرات (§18) واستراتيجية الملفات (§9) والهيكل المقترح (§19) — بالحرفيتين: **"يجب أن تكون الوثائق متزامنة مع ملفات الإعدادات الفعلية"** و**"يجب عدم افتراض أن ملف .env واحد مناسب لجميع الخدمات أو البيئات"**.

## النطاق

استراتيجية الملفات · قواعد الإدارة · السمات العشر · الهيكل المقترح · الجسد.

## التفاصيل التقنية

### 1) استراتيجية الملفات (§9.1..9.2 — بالجسد)

.env.example (نموذج غير سري — القالب الموحد 9 مجموعات) · .env (ملف محلي سري لا يرفع — غائب بمستودع + .gitignore) · .gitignore (يمنع الأسرار — منفذ) · Configuration Documentation (هذه السلاسل) · Secret Store (المصدر المخصص — بقرار CFG-006) — والحرفية: **"يجب عدم افتراض أن ملف .env واحد مناسب لجميع الخدمات أو البيئات"** — والجسد يطبقها: مجموعات مستقلة بالقالب + قوائم بيئات ×3 (dev/staging/prod) + فصل FE (NEXT_PUBLIC_) — ومسار backend/ في المخطط فعلياً apps/backend (بنية المستودع الحقيقية).

### 2) سمات توثيق المتغير (§18 — العشر الحرفية)

Name (اسم المتغير) · Description (الغرض) · Type (نوع البيانات) · Required (إلزامي أم اختياري) · Default (الافتراضية) · Sensitive (بيانات حساسة) · Scope (التطبيق أو الخدمة) · Environments (البيئات) · Validation (شروط الصحة) · Owner (المسؤول) — والقالب القائم يوفي أول ست منفذة ([مطلوب]/[اختياري] · التعليق · القيم) — والسمات الباقية (Scope · Environments · Validation · Owner) بمعيار كل متغير جديد — والحرفية: **"يجب أن تكون الوثائق متزامنة مع ملفات الإعدادات الفعلية"** (قيد فحص مستمر — أي متغير بلا سجل = انحراف CFG-013).

### 3) الهيكل المقترح (§19 — بالحرفية)

docs/configuration/: README.md · architecture.md · environments.md · environment-variables.md · secrets-management.md · configuration-validation.md · configuration-security.md · configuration-change-management.md · troubleshooting.md · adr/ — **"هذا هيكل مقترح، ولا يعني إنشاء هذه الملفات حالياً"** — والجسد الفعلي: docs/engineering/development-environment/configuration/ (CFG-001..016 — هذه السلسلة بمعرفاتها الموحدة) تغطي الموضوعات ذاتها — والترحيل (إن وافق) بقرار معتمد (§24: لا تعديل Repository).

### 4) الاستراتيجية المستهدفة

معيار السمات العشر ملزم لكل متغير جديد — والمزامنة قيد آلي مستقبلي (CI Checks — CFG-013) — والمشكلة الملهمة (Missing Documentation Medium — §23) Configuration Registry تعالجها.

## الاعتماديات

[environment-variables-registry.md](environment-variables-registry.md) — CFG-005 · [configuration-drift-detection.md](configuration-drift-detection.md) — CFG-013 · قرار ADR-11210.

## معايير القبول

AC-06 (تقاطع السجل) — السمات العشر · AC-15 (تقاطع الانحراف — المتغير غير الموثق).

## المراجع

- [../../../.env.example](../../../../.env.example) — القالب · [../local-services/configuration-specification.md](../local-services/configuration-specification.md) — LS-012 · [../workflow/developer-onboarding-guide.md](../workflow/developer-onboarding-guide.md) — LDW-013.
