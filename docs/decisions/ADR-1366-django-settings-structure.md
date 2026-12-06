# ADR-1366: هيكل إعدادات Django (Django Settings Structure)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1366 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Proposed** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## السياق (Context)

§8.2 البنية الخماسية (base · development · testing · production) — **"هذه بنية مقترحة وليست ملفات منفذة"** (حرفياً) — **والفعلي منفذ مطابقاً حرفياً**: config/settings ×5 (الخمسة بالأسماء نفسها) + المبادئ السبعة مطبقة (os.environ بقيم آمنة · رفض غياب [مطلوب] بالإنتاج · DJANGO_SETTINGS_MODULE يمنع Development بالإنتاج) — وper-file-ignores بRuff تعترف بنمط import * القياسي.

## بيان المشكلة (Problem)

أي هيكل إعدادات يُعتمد رسمياً وكيف يمنع تسرب الإعدادات بين البيئات؟

## محددات القرار (Decision Drivers)

التطابق الحرفي القائم · §24/§25 (لا تعديل تكوين) · BE-009 (Centralized Configuration) · ruff per-file-ignores القائم.

## البدائل (Alternatives)

1. **django-environ/مكتبات** — مرفوض: "لا تتم إضافة مكتبة لمجرد أنها شائعة" — os.environ كافٍ.
2. **ملف إعدادات واحد بشرطية** — مرفوض: يكسر الفصل القائم والمطابق للمقترح.
3. **إعادة تسمية settings** — مرفوض: §25 — والقائم مطابق أصلاً.

## القرار المقترح (Proposed Decision)

اعتماد الهيكل الخماسي القائم **رسمياً كما هو** (تطابق حرفي مع §8.2) — المبادئ السبعة معياراً — أي إعداد جديد يضاف بالطبقة الصحيحة بقرار — التفصيل: [BE-005](../engineering/development-environment/backend/django-environment-specification.md) و[BE-009](../engineering/development-environment/backend/configuration-specification.md).

## العواقب (Consequences)

إيجابية: القرار مؤسس بالتطابق الكامل بين المقترح والقائم. سلبية: لا نواقص جوهرية — نمط import * موثق بتجاوزات Ruff.

## المخاطر (Risks)

Insecure Configuration (Critical — §24) — Secret Isolation (قاعدة §12) تعالج.

## الأثر الأمني (Security Impact)

production منفصلة حصراً — منع Development بالإنتاج — إغلاق تسرب الإعدادات.

## الأثر التشغيلي (Operational Impact)

DJANGO_SETTINGS_MODULE مفتاح التبديل بلا كود.

## الأثر على الاختبار (Testing Impact)

config.settings.testing بpytest ini_options — عزل الاختبار من التطوير.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [BE-005](../engineering/development-environment/backend/django-environment-specification.md).
