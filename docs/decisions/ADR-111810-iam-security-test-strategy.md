# ADR-111810: اعتماد استراتيجية اختبار الهوية والتفويض (IAM Security Test Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111810 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## السياق (Context)

حالات المصادقة الحادية عشرية والتفويض الثمانية والمثال المعلن (Provider→Provider's product → Access denied) — **"لا يكفي اختبار أن المستخدم يرى الواجهة المناسبة؛ يجب اختبار رفض الطلب غير المصرح به من Backend نفسه"** (سلف D-111209) — **والجسد الحي**: identity_access الوحدة الحية والمصادِقات الافتراضية وJWT المؤجل.

## بيان المشكلة (Problem Statement)

هل يُختبر IAM كتطبيق صحي أم كوجود واجهات؟

## محددات القرار (Decision Drivers)

الحرفية السلفية (رفض الطلب من Backend) · الحالات التسع عشرية · المثال المعلن (Evidence الحقيقي — Audit) · الجسد الحي (DDD).

## البدائل (Options Considered)

1. **اختبار واجهات فقط** — مرفوض: الحرفية السلفية الحرفية تمنعه (الرفض من Backend).
2. **بناء Test Suites أمنية جديدة فوراً** — مرفوض: tests/security غير منشأة (§30 تصوري و§36).
3. **اعتماد الاستراتيجية فوق الوحدة الحية** — مقبول: الحالات موثقة والسلفية متسقة والمثال معلن.

## القرار (Decision) والمسوغة (Rationale)

اعتماد الاستراتيجية بمنطق "اختبار صحة التطبيق لا مجرد وجوده" — والحالات مربوطة بالوحدة الحية والمثال المعلن بنمط السلف — التفصيل: [../security-testing/iam-security-test-specification.md](../security-testing/iam-security-test-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: الاختبار مربوط بالرفض الفعلي (Evidence — Audit). سلبية: بلا Test Suites أمنية منفذة — الحالية 22 نمطاً.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — الوحدة والمدققات الحية كما هي.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-testing/iam-security-test-specification.md](../security-testing/iam-security-test-specification.md).
