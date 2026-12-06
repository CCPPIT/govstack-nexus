# ADR-11198: معمارية التكوين (Configuration Architecture)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11198 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## السياق (Context)

§1 المبدأ الأساسي: **"Configuration is externalized, validated, environment-specific, and securely managed."** والأسئلة الثمانية المؤسسة — و§4.1 المعمارية العليا (Sources → Loader → Validator → Settings → FE/BE) و§4.2 الطبقات الخمس والحرفية: **"يجب عدم وضع الأسرار ضمن Default Configuration"** — والجسد: القالب الموحد (24 متغيراً بلا أسرار) + settings ×4 + env_file — و§24: تعديل Settings وإنشاء ملفات محظور.

## بيان المشكلة (Problem)

أي معمارية تكوين تُعتمد رسمياً للمكونات المتعددة؟

## محددات القرار (Decision Drivers)

المبدأ الحاكم · الطبقات الخمس · الحرفية (الأسرار خارج الافتراضيات) · الجسد القائم · CFG-001..012 الأهداف · §24.

## البدائل (Options)

1. **توزيع الإعدادات على المكونات دون مركزية** — مرفوض: CFG-001 (Centralized Configuration) — "عدم افتراض ملف .env واحد" يقول عدم الافتراض لا التشتيت.
2. **تضمين الإعدادات بالشيفرة** — مرفوض: المبدأ "externalized" حرفياً.
3. **بلا معمارية** — مرفوض: الأسئلة الثمانية صريحة — الفوضى تعارض المبدأ.

## القرار المقترح (Proposed Decision)

معمارية **المصادر-الثلاثية-المتدرجة**: Defaults (آمنة بلا أسرار) · Environment Variables (بيئية) · Secret Store (مؤجل بقرار CFG-006) → Loader → Validator → Settings — والجسد القائم نمطاً معتمداً — والأسرار خارج Default Configuration حرفياً — التفصيل: [CFG-001](../engineering/development-environment/configuration/configuration-architecture.md).

## العواقب (Consequences)

إيجابية: إطار موحد يجيب الأسئلة الثمانية — الجسد متسق سلفاً. سلبية: بلا Secret Store محلياً — بقراره.

## المخاطر (Risks)

Configuration Drift (High — §23) — المعمارية والسجل تحدانهما.

## الأثر الأمني (Security Impact)

الأسرار خارج الافتراضيات — Secret Leakage (Critical) معالجة بطبقة المصادر.

## الأثر التشغيلي (Operational Impact)

مسار تحميل موحد عبر المكونات — لا تفريق.

## الأثر على الاختبار (Testing Impact)

:memory: + EAGER بلا اعتماد تكوين خارجي — عزل.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [CFG-001](../engineering/development-environment/configuration/configuration-architecture.md).
