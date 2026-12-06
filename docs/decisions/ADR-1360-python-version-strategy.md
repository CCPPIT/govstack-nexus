# ADR-1360: استراتيجية إصدار Python (Python Version Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1360 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## السياق (Context)

§5.2 المتطلبات السبعة و**"لا يتم تثبيت إصدار محدد قبل إجراء Compatibility Audit"** حرفياً — والقائم: requires-python ">=3.12" + target-version py312 + CI python 3.12 + بيئة تحقق معزولة 3.13.18 بDjango 5.2.20 (توافق فعلي حي) — وسلف المرحلة 11: ADR-1103.

## بيان المشكلة (Problem)

أي إصدار Python موحد وأي سياسة ترقية، دون تثبيت الآن (§25: Python Installation NOT AUTHORIZED)؟

## محددات القرار (Decision Drivers)

requires-python القائم · توافق Django>=5.1,<5.3 وDRF>=3.15,<3.17 المعلن · الحرفية §5.2 · Ruff target-version py312.

## البدائل (Alternatives)

1. **قفل صلب ==3.12 الآن** — مرفوض: الحرفية تمنع قبل التدقيق — والنطاقات أسلوب المستودع.
2. **الترك حر بلا توثيق** — مرفوض: يخالف المتطلبين 5 و6 (التوثيق والتوحيد).
3. **القفز لإصدار أحدث فوراً** — مرفوض: الترقية بمراجعة سياسة الترقية (بند 7).

## القرار المقترح (Proposed Decision)

الأرضية الموحدة requires-python ">=3.12" (موثقة بالمشروع) مرجعاً مؤقتاً — والحسم النهائي للإصدار الموحد بتدقيق التوافق الموحد ([BE-019](../engineering/development-environment/backend/compatibility-audit-plan.md)) مع Django LTS 5.2 وDRF — والنتيجة تعلن بقرار معتمد — التفصيل: [BE-002](../engineering/development-environment/backend/python-runtime-specification.md).

## العواقب (Consequences)

إيجابية: مرجع موحد قابل للحسم بالتدقيق. سلبية: القفل الرقمي معلق.

## المخاطر (Risks)

Python Version Conflict (High — §24) — Runtime Governance يعالج.

## الأثر الأمني (Security Impact)

إصدار مدعوم يلقي التصحيحات الأمنية — بند التدقيق.

## الأثر التشغيلي (Operational Impact)

توحيد بيئات المطورين وCI — انخفاض "يعمل عندي".

## الأثر على الاختبار (Testing Impact)

22 اختباراً حياً بإصداري 3.12 (CI) و3.13 (تحقق) — توافق مثبت.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [BE-002](../engineering/development-environment/backend/python-runtime-specification.md).
