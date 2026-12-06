# ADR-1368: استراتيجية حدود DDD (DDD Boundary Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1368 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## السياق (Context)

§10 المبدأ الحرفي: **"Django هو Framework، وليس هو Domain Model"** و**"يجب أن يبقى Domain Layer مستقلاً عن Django قدر الإمكان"** والقواعد الست — **والفعلي منفذ وآلي**: identity_access/domain بلا Django/HTTP (اختبار الكيان مباشرة حي) + فاحص طبقات (validate-backend-layers.py exit 0) + test_layer_boundaries.py وtest_module_graph.py — والفجوات التسمية: application/interfaces بالمسار المكافئ · aggregates فارغة قائمة.

## بيان المشكلة (Problem)

أي استراتيجية حدود تُعتمد رسمياً وكيف تُحسم الفجوات التسمية وتتوسع للوحدات الجديدة؟

## محددات القرار (Decision Drivers)

القواعد الست حرفياً · الحرفية "لا ينبغي إنشاء طبقات شكلية دون قيمة حقيقية" · §25 (لا إعادة هيكلة) · الفاحص الآلي القائم.

## البدائل (Alternatives)

1. **تخفيف النقاء للسرعة** — مرفوض: يكسر المبدأ الحرفي والفاحص القائم.
2. **تسمية إلزامية صارمة فوراً (interfaces/aggregates)** — مرفوض: §25 — الفجوات بقرار مستقبلي دون إعادة هيكلة.
3. **DDD كامل لكل وحدة فوراً** — مرفوض: الطبقات الشكلية حرفياً — التوسع عند أول كود فعلي.

## القرار المقترح (Proposed Decision)

استراتيجية **النقاء-الآلي**: القواعد الست ملزمة لكل كود جديد، محفوظة آلياً بالفاحص — وحدود كل وحدة جديدة تُعلن بقرارها (Bounded Contexts مرشحة لا ملزمة — حرفياً) — والفجوات التسمية الموثقة تُحسم بقرار دون إعادة هيكلة — التفصيل: [BE-008](../engineering/development-environment/backend/ddd-compatibility-specification.md).

## العواقب (Consequences)

إيجابية: الحدود محفوظة آلياً لا بالاتفاق الشفهي. سلبية: التسمية الموحدة معلقة بقرار — الفاحص الحالي هو الضابط.

## المخاطر (Risks)

Django Domain Coupling (High — §24) — المعالج الحرفي (Architecture Boundaries) قائم فعلاً.

## الأثر الأمني (Security Impact)

عزل Domain عن HTTP يضيق سطح الهجمات على منطق الأعمال.

## الأثر التشغيلي (Operational Impact)

فهم موقع كل مسؤولية — Maintainable.

## الأثر على الاختبار (Testing Impact)

اختبار Domain دون HTTP Server (§16.3 بند 6) — منفذ حياً.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [BE-008](../engineering/development-environment/backend/ddd-compatibility-specification.md).
