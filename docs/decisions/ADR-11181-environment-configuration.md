# ADR-11181: تكوين البيئة (Environment Configuration)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11181 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) — **حالة §19 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## السياق (Context)

§9.1 الفصل الرباعي (Application Configuration · Container Configuration · Environment Variables · Runtime Secrets) و§9.2 الثمانية — و§9.3 الحرفية: **"هذه أسماء توضيحية فقط، ولا تمثل ملف إعدادات معتمداً"** — والجسد: .env.example (9 مجموعات) + env_file بالcompose + settings ×4 + قوالب ×3 + .dockerignore (**/.env) — و§23: تعديل ملفات المشروع محظور.

## بيان المشكلة (Problem)

أي نموذج تكوين حاويات يُعتمد دون كسر القالب المعتمد؟

## محددات القرار (Decision Drivers)

الرباعية والثمانية · الحرفية (الأسماء التوضيحية لا المعتمدة) · القالب الموحد (ROOT-008 · LS-012) · Configuration Drift (High — §22) · §23.

## البدائل (Options)

1. **تبني أسماء §9.3 (DATABASE_URL · DJANGO_SECRET_KEY ...) كملف معتمد** — مرفوض: الحرفية صريحة ("توضيحية فقط") — والمجموعات القائمة هي المعتمدة.
2. **config مضمّن بالصور** — مرفوض: يخالف الفصل الرباعي (Container ≠ Application config).
3. **ملفات .env لكل حاوية** — مرفوض جزئياً: يفكك القالب الموحد — env_file المركزي القائم نمطاً.

## القرار المقترح (Proposed Decision)

نموذج **الفصل-الرباعي بالقالب-القائم**: المجموعات التسع القائمة مصدر الحقيقة — والصور تستقبلها env_file تشغيلياً (بلا أسرار بالDockerfile/Images — متطلب 1-2 منفذ) — وامتداد أي مجموعة خدمة جديدة بقرار — والحرفية تحمي من الاستبدال — التفصيل: [CON-008](../engineering/development-environment/containers/environment-configuration-strategy.md).

## العواقب (Consequences)

إيجابية: صفر هجرة تكوين — Drift محدود بقرارات. سلبية: بلا متغيرات حاويات جديدة — بقراراتها.

## المخاطر (Risks)

Configuration Drift (High — §22) — Standardization (القوالب ×3 + القالب الموحد) تعالج.

## الأثر الأمني (Security Impact)

عدم تخزين كلمات المرور بالDockerfile وعدم تضمين API Keys بالImages — منفذان.

## الأثر التشغيلي (Operational Impact)

نسخ→تعديل→تشغيل القائم يعمل مع الحاويات كما هو.

## الأثر على الاختبار (Testing Impact)

testing.py بلا اعتماد متغيرات حاويات — عزل.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [CON-008](../engineering/development-environment/containers/environment-configuration-strategy.md).
