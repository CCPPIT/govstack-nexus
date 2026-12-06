# ADR-111903: اعتماد معمارية المراقبة الأمنية (Monitoring Architecture)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111903 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## السياق (Context)

النطاق الرباعي (Application · Infrastructure · Identity · Data Security) بالأحداث المهمة والطبقات التسع — **"هذا نموذج معماري مقترح، وليس وصفاً لبنية تشغيلية موجودة"** — والجسد الحي: compose الخماسي وci.yml الوحيد والسجلات السلفية D-111718 والمراقبة السلفية D-111613.

## بيان المشكلة (Problem Statement)

هل تُعتمد معمارية مراقبة موحدة أم مراقبة مجزأة لكل مكون؟

## محددات القرار (Decision Drivers)

النطاق الرباعي · الطبقات التسع · الاتساق السلفي (D-111613 بحسب Hosting Strategy) · خارج النطاق (لا Collectors ولا بنية جديدة).

## البدائل (Options Considered)

1. **نشر Collectors وPrometheus فوراً** — مرفوض: "إعداد Log Collectors" و"إنشاء لوحات مراقبة" حرفياً خارج النطاق (§30).
2. **مراقبة مجزأة لكل مكون** — مرفوض: تكسر الربط (Correlation) وتضاعف التكلفة.
3. **اعتماد المعمارية الرباعية-التسعية توثيقياً** — مقبول: النطاق محدد والطبقات متكاملة مع السلف.

## القرار (Decision) والمسوغة (Rationale)

اعتماد معمارية المراقبة (النطاق الرباعي بالطبقات التسع) كتصميم — والمنظومة المرشحة "قائمة مرشحين" والحد الأدنى عند الاعتماد — التفصيل: [../security-operations/security-monitoring-specification.md](../security-operations/security-monitoring-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: تغطية المصادر قابلة للتقييم (Log Source Coverage — D-111919). سلبية: بلا مراقبة منشورة — NOT DEPLOYED.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — compose وci.yml كما هما.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-operations/security-monitoring-specification.md](../security-operations/security-monitoring-specification.md).
