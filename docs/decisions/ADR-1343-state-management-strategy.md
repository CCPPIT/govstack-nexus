# ADR-1343: استراتيجية إدارة الحالة (State Management Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1343 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 |

## السياق (Context)

§4 مرشحان: **TanStack Query (API Server State)** و**Zustand (Client State)** — **ولا أحدهما مثبت بpackage.json** — وقاعدة العزل الحرفية القائمة: "لا يتم إضافة State Management Library دون حاجة فعلية" (§6.3 — DEA-003).

## بيان المشكلة (Problem)

متى وكيف تعتمد طبقات الحالة دون Overengineering؟

## محددات القرار (Decision Drivers)

الحرفية "دون حاجة فعلية" · Overengineering High (§23) — MVP Scope Control · Server Components-first (§8.2) · §24.

## البدائل (Alternatives)

1. **تثبيت TanStack+Zustand استباقياً** — مرفوض: يخالف "دون حاجة فعلية" حرفياً + Overengineering.
2. **Redux Toolkit** — مرفوض: أثقل من الحاجتين المحددتين §4.
3. **حظر دائم** — مرفوض: الخياران مرشحان ب§4 — القرار عند أول حاجة.

## القرار المقترح (Proposed Decision)

استراتيجية **الاحتياج-القائد**: Server Components + العقد القائمة تغطيان الحالة الحالية (placeholders بلا حالة معقدة) — TanStack Query عند أول Server State حقيقي، وZustand عند أول Client State عابر-بالمكونات — كل اعتماد ببوابة §9.3 وبقرار — والتوثيق بحدود الطبقات (أين تعيش الحالة بFSD) — التفصيل: [FE-001](../engineering/development-environment/frontend/frontend-architecture-specification.md) (المكدس).

## العواقب (Consequences)

إيجابية: لا حمل بلا حاجة — MVP Scope Control حرفياً. سلبية: بلا طبقة حالة الآن — المؤسسون يتصرفون عند الحاجة.

## المخاطر (Risks)

Overengineering (High) — الحرفية والحاجة-القادة تعالجان.

## الأثر الأمني (Security Impact)

"تجنب Sensitive Data في Browser Storage" (FE-014) — الحالة المعتمدة مستقبلاً تخضع له.

## الأثر التشغيلي (Operational Impact)

Bundle أصغر بلا مكتبات غير مستخدمة.

## الأثر على الاختبار (Testing Impact)

لا اختبارات حالة الآن — طبقة Integration Testing تتوسع بقرارها.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [FE-001](../engineering/development-environment/frontend/frontend-architecture-specification.md).
