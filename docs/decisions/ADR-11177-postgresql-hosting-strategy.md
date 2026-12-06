# ADR-11177: استراتيجية استضافة PostgreSQL (PostgreSQL Hosting Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11177 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) — **حالة §19 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## السياق (Context)

§4.2: PostgreSQL "Optional" و§6.2: "postgres **core أو external-db**" حرفياً — والسلف الحاكم: DBE-003 (استضافة القاعدة: Native Windows / WSL2 / Docker — **PENDING DECISION**) وADR-1382 وADR-1381 (الاستضافة المحلية) — والجسد: حاوية postgres:16-alpine معلنة + nexus_pgdata + بوابة §24 البند الرابع ("مراجعة PostgreSQL Hosting Decision مع Phase 11.1.5") — و§23.

## بيان المشكلة (Problem)

أي مسار استضافة للقاعدة داخل المعمارية التحويلية يُعتمد تصميمياً؟

## محددات القرار (Decision Drivers)

"core أو external-db" الحرفية · سلف DBE-003 الحاكم (لا flip) · الأداء (Windows FS — CON-012) · الاستمرارية (Critical Rule — ADR-11179) · §23.

## البدائل (Options)

1. **حسم التحويل-الحاوية الآن** — مرفوض: سلف DBE-003 PENDING حرفياً — لا قرار قبل القياس.
2. **external-db إلزامياً** — مرفوض جزئياً: يهدم الجسد المعلن (الحاوية من REP-009) بلا مبرر قياسي.
3. **بلا توثيق للمسارين** — مرفوض: البوابة تشترط المراجعة مع 11.1.5.

## القرار المقترح (Proposed Decision)

مسار **التقاطع-المعلن**: الحاوية القائمة جسد التحويل المعلن (core — نمطاً) وخيار external-db محفوظ (متسق مع §6.2) — **والحسم النهائي مقترن بقرار DBE-003 المعتمد** (قياس Native/WSL2/Docker الفعلي) — ولا flip لأي سلف — والاستمرارية بقرار ADR-11179 — التفصيل: [CON-001](../engineering/development-environment/containers/containerization-architecture.md) و[CON-003](../engineering/development-environment/containers/compose-design.md).

## العواقب (Consequences)

إيجابية: سلسلة القرارات متسقة بلا تناقض — الحسم مبرر بالقياس. سلبية: القرار النهائي معلق بسلفه — موثق.

## المخاطر (Risks)

Data Loss (**Critical** — §22) — Volume Strategy (ADR-11179) تعالج.

## الأثر الأمني (Security Impact)

عدم نشر PostgreSQL للعامة (§7.2) + صلاحيات DBE-007 معياران.

## الأثر التشغيلي (Operational Impact)

الحاوية المعلنة بلا تغيير — healthcheck pg_isready نمط الجاهزية.

## الأثر على الاختبار (Testing Impact)

الاختبار :memory: حصراً — لا قاعدة حاويات اختبارية.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [CON-001](../engineering/development-environment/containers/containerization-architecture.md).
