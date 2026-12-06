# ADR-1383: أداة الإدارة الرسومية (Database Management GUI)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1383 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## السياق (Context)

§10: pgAdmin (خمسة استخدامات) وDBeaver (خمسة) وpsql Recommended — **"Database Management Tool: PENDING DECISION"** (§1) و**"يفضل اختيار أداة رسومية رئيسية واحدة لتجنب ازدواجية الأدوات دون فائدة"** (§10.4 حرفياً) — والقائم: لا أداة رسومية مثبتة ولا حاوية لها (§25: تثبيت pgAdmin أو DBeaver محظور).

## بيان المشكلة (Problem)

أي أداة رسومية واحدة تُعتمد رسمياً ومتى؟

## محددات القرار (Decision Drivers)

مبادئ §4.2 التسعة (خاصة Windows Support وDeveloper Experience وOperational Complexity) · "أداة واحدة" · §25 · psql أساس التشخيص دائماً.

## البدائل (Alternatives)

1. **pgAdmin الآن** — مرفوض: §25 + المقارنة المعلقة — تقييمه بمعايير §4.2 عند الحاجة.
2. **DBeaver الآن** — مرفوض: نفس البوابة — أعم أفقياً لكن ثقيل حرفياً بالتعقيد التشغيلي.
3. **الاثنان معاً** — مرفوض: "ازدواجية الأدوات دون فائدة" حرفياً.

## القرار المقترح (Proposed Decision)

psql (CLI) أساس التشخيص والإدارة اليومية (Recommended حرفياً — عبر الحاوية) — والأداة الرسومية الواحدة تُختار بمعايير §4.2 عند أول حاجة فعلية موثقة وتُعتمد بقرار — لا تثبيت الآن — التفصيل: [DBE-004](../engineering/development-environment/database/database-tools-specification.md).

## العواقب (Consequences)

إيجابية: بلا ازدواجية ولا حمل — psql يكفي مرحلة التطوير. سلبية: بلا GUI الآن — أول حاجة تفتح القرار.

## المخاطر (Risks)

Local Environment Drift (Medium) — قاعدة "أداة واحدة معتمدة" تمنع الانتشار.

## الأثر الأمني (Security Impact)

أداة واحدة مدققة — بلا قنوات وصول متعددة غير محكومة.

## الأثر التشغيلي (Operational Impact)

docker exec psql متاح فوراً بلا تثبيت — التشخيص غير معطل.

## الأثر على الاختبار (Testing Impact)

لا أثر — الاختبار بلا GUI.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [DBE-004](../engineering/development-environment/database/database-tools-specification.md).
