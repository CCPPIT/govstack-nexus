# ADR-111408: تصميم مراحل الـPipeline (Pipeline Stage Design)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111408 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) — **حالة §22 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.14 — ضمن 11.1 |

## السياق (Context)

§11.3 المراحل الربع عشر بأولوياتها (Must ×12 · Should ×1 · Conditional ×1) ومسار PR الثماني (§11.4) والحرفية الحاكمة: **"لا يجوز دمج التغيير إذا فشل أحد الشروط الإلزامية، باستثناء استثناء رسمي موثق ومصرح به وفق Governance Policy"** — والحرفية المعمارية: **"هذا مخطط معماري مقترح، وليس وصفاً لمسار CI موجود حالياً"** — والجسد: 01..07 نمطاً منفذة فعلاً (ci.yml) والبقية بأدواتها.

## بيان المشكلة (Problem)

أي تصميم مراحل يُعتمد دون إبطاء الدمج؟

## محددات القرار (Decision Drivers)

الأولويات (E2E Should لا Must — Publishing Conditional) · الحرفية الحاكمة (لا دمج بفشل إلزامي إلا استثناء موثق) · الجسد الحي (01..07 فعلاً) · §26.

## البدائل (Options)

1. **الكل Must لكل تغيير** — مرفوض: E2E "Should" حرفياً + Unmaintainable E2E (§25).
2. **تخفيف الإلزامية بلا موثق** — مرفوض: الحرفية صريحة ("باستثناء استثناء رسمي موثق ومصرح به").
3. **بلا تصميم مراحل** — مرفوض: TA-003/TA-004 أهداف معلنة — والجسد يشتغل فعلاً نمطاً.

## القرار المقترح (Proposed Decision)

تصميم **المراحل-الأربع-عشر-الموزونة**: 01..07 (نمط الحي المعتمد) فوراً — و08..13 (Contract · Integration · Security · Coverage · Gates) بقرارات أدواتها — و10 (E2E Should) و14 (Conditional) بالتقييل — والحرفية الحاكمة قيد الدمج الدائم (الاستثناء الموثق الوحيد بابها) — التفصيل: [D-111408](../engineering/development-environment/testing/automation/ci-pipeline-architecture.md).

## العواقب (Consequences)

إيجابية: دمج محكم — الأولويات توازن السرعة والشمول. سلبية: بلا مراحل 08..14 — بأدواتها.

## المخاطر (Risks)

Excessive Test Duration (§25) — "Parallelization and Selection" تعالج.

## الأثر الأمني (Security Impact)

Stage 11 (Security Scanning — Must) — ولا أسرار مكشوفة (الشرط 7).

## الأثر التشغيلي (Operational Impact)

ci.yml كما هو — الامتداد بقرارات معتمدة.

## الأثر على الاختبار (Testing Impact)

Quality Gate Evaluation (13 — Must) نتيجة البوابة — PASS/FAIL صريحان.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §27). — التفصيل: [D-111408](../engineering/development-environment/testing/automation/ci-pipeline-architecture.md).
