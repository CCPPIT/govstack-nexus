# ADR-1131: استراتيجية إصدار Node.js (Node.js Version Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1131 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 |

## السياق (Context)

§5.1 حرفياً: المتطلبات الخمسة (تحديد إصدار مدعوم · توحيد بين المطورين · توثيق التثبيت · منع الاختلاف · مراجعة التوافق مع Next.js وpnpm) — والقائم: engines node>=20.11.0 + CI node 20 + setup-dev.ps1 يفحص node — و§5.2: "Decision Status: PENDING TECHNICAL REVIEW".

## بيان المشكلة (Problem)

أي إصدار Node يُلزم به المشروع وأي استراتيجية توحيد، دون تثبيت الآن؟

## محددات القرار (Decision Drivers)

engines المعلن · توافق next ^15.1 · §24 (Installing Node.js محظور) · "لا يتم اعتماد أرقام الإصدارات قبل مراجعة التوافق الفعلي" (عرف المرحلة 11).

## البدائل (Alternatives)

1. **تثبيت Node الآن** — مرفوض: §24 حرفياً.
2. **قفل صلب (==20.11.0)** — مرفوض جزئياً: النطاقات القائمة أسلوب المستودع — الحسم بمراجعة التوافق.
3. **ترك الإصدار حراً** — مرفوض: يخالف المتطلب الثاني حرفياً.

## القرار المقترح (Proposed Decision)

الالتزام بengines (>=20.11.0) أساس المواءمة + الحسم النهائي للإصدار الموحد بمراجعة توافق فعلية مع Next ^15.1 وpnpm 9.15.9 — والتوثيق بREADME والسكربتات — التفصيل: [FE-002](../engineering/development-environment/frontend/runtime-specification.md).

## العواقب (Consequences)

إيجابية: مرجع توحيد واضح قابل للحسم بالمراجعة. سلبية: القرار النهائي معلق ببوابته.

## المخاطر (Risks)

Runtime Version Conflict (High — §23) — Version Governance يعالجها.

## الأثر الأمني (Security Impact)

إصدار LTS مدعوم يلقي ترقيات أمنية — ضمن الحسم.

## الأثر التشغيلي (Operational Impact)

بيئة متطابقة محلياً وCI — انخفاض فروق "يعمل عندي".

## الأثر على الاختبار (Testing Impact)

vitest وbuild تعمل بإصدار موحد — نتائج متطابقة.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [FE-002](../engineering/development-environment/frontend/runtime-specification.md).
