# ADR-1340: استراتيجية عميل الـAPI (API Client Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1340 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 |

## السياق (Context)

§12 التدفق الحرفي والمتطلبات العشرة — **والقائم**: packages/api-client/src/index.ts (baseURL من NEXT_PUBLIC_API_BASE_URL ?? "/api/v1") + العقد api-v1.yaml + /api/v1/ خلفياً — و§24: Implementing API Integration محظور.

## بيان المشكلة (Problem)

أي نمط عميل يُعتمد (fetch خام · Axios · TanStack فوقه) وكيف تُحكم المتطلبات العشرة؟

## محددات القرار (Decision Drivers)

القائم المركزي · Type-Safe Integration (§9.1) · Server State مرشح (ADR-1343) · §24 · "يجب ألا تعتمد واجهات المستخدم على تفاصيل Django الداخلية".

## البدائل (Alternatives)

1. **Axios الآن** — مرفوض: اعتمادية جديدة §24 + الافتراضي الأصلي fetch القائم كافٍ للأساس.
2. **TanStack Query فوراً** — مرفوض: Server State قرار معلق منفصل (ADR-1343).
3. **عملاء لكل ميزة** — مرفوض: يكسر Centralized Configuration (§12 حرفياً).

## القرار المقترح (Proposed Decision)

العميل المركزي المطبَّق (packages/api-client) أساس الاستراتيجية — Typed Request/Response يكتمل بتوليد العقد (ADR-1341) — Timeout/Retry/Pagination/Upload/File بحالاتها المعلقة عند أول حاجة فعلية — ولا تفاصيل Django تتجاوز العقد — التفصيل: [FE-009](../engineering/development-environment/frontend/api-client-specification.md).

## العواقب (Consequences)

إيجابية: أساس قائم قابل للتوسعة بقرارات. سلبية: المتطلبات الستة الأخيرة معلقة بقراراتها.

## المخاطر (Risks)

API Contract Drift (High) — العقد المشترك + التوليد المستقبلي يعالجان.

## الأثر الأمني (Security Impact)

مركزية إعداد الأمان (بلا Tokens بالكود — FE-011) وتوحيد Error Handling الآمن.

## الأثر التشغيلي (Operational Impact)

/api/v1/ مسار نسخة ثابت — التوافق مع الإصدارات المستقبلية.

## الأثر على الاختبار (Testing Impact)

اختبار العقد الآلي فجوة CI مسجلة — بقرارها المعتمد.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [FE-009](../engineering/development-environment/frontend/api-client-specification.md).
