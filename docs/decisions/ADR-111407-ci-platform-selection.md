# ADR-111407: اختيار منصة CI (CI Platform Selection)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111407 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) — **حالة §22 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.14 — ضمن 11.1 |

## السياق (Context)

§11.1: **"منصة مرشحة للتقييم: GitHub Actions"** ومعاييرها العشرة — **والحرفية الحاكمة: "لا يُعتبر GitHub Actions معتمداً حتى مراجعة منصة الاستضافة الفعلية وقرار المشروع"** — والجسد: ci.yml فعلي بGitHub Actions (بنية قائمة) — و§26 (إنشاء Workflows وتعديل Settings محظوران).

## بيان المشكلة (Problem)

أي منصة CI يُعتمد بقرار المشروع؟

## محددات القرار (Decision Drivers)

الحرفية الحاكمة (لا اعتماد دون مراجعة) · المعايير العشرة · الجسد (ci.yml القائم فعلاً بGitHub Actions) · §26.

## البدائل (Options)

1. **اعتماد GitHub Actions فوراً** — مرفوض: الحرفية صريحة ("لا يُعتبر... معتمداً حتى مراجعة منصة الاستضافة الفعلية وقرار المشروع").
2. **منصة أخرى** — مرفوض: الجسد القائم (ci.yml فعلي) — والهجرة تعارض Frozen (§26).
3. **بلا منصة** — مرفوض: المسار قائم فعلاً — والتراجع بلا مبرر.

## القرار المقترح (Proposed Decision)

تأكيد **GitHub Actions** منصةً للمسار الحي **بعد** المراجعة الكاملة بالمعايير العشرة وقرار المشروع المعتمد (الحرفية حرفياً — لا اعتماد مسبق) — والبنية القائمة (ci.yml الوحيد) مجمدة بلا تعديل حتى القرار (§26) — وWindows Compatibility معياراً حاكماً (سلاسل المحطة السلفية) — التفصيل: [D-111408](../engineering/development-environment/testing/automation/ci-pipeline-architecture.md).

## العواقب (Consequences)

إيجابية: الاعتماد مبنياً على مراجعة لا افتراض. سلبية: بلا اعتماد نهائي — القرار معلق بالبوابة.

## المخاطر (Risks)

Environment Differences (§25) — "Environment Parity" والحرفية (لا اعتماد محلياً فقط) تعالجان.

## الأثر الأمني (Security Impact)

Security Permissions وSecrets Management من المعايير العشرة — والPRs غير الموثوقة (D-111414).

## الأثر التشغيلي (Operational Impact)

ci.yml القائم كما هو — أي توسع بقرار معتمد.

## الأثر على الاختبار (Testing Impact)

CI Orchestrator طبقة التنسيق السابعة (D-111402) — بلا جديد الآن.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §27). — التفصيل: [D-111408](../engineering/development-environment/testing/automation/ci-pipeline-architecture.md).
