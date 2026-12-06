# ADR-112116: تأجيل اكتشاف شذوذ التكلفة (Cost Anomaly Detection)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112116 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.21 — ضمن 11.1 |

## السياق (Context)

السيناريوهات CAD-001..010 والتدفق الثماني — الاعتماد التصعيدي ("Approval if Required") والمصالحة المحكومة ("Controlled Remediation") — وR-112111 (Budget Alert Misconfiguration — Alert Testing) — والجسد: صفر اكتشاف فعلي.

## بيان المشكلة (Problem Statement)

هل يُعتمد اكتشاف آلي قبل بيانات تكلفة؟

## محددات القرار (Decision Drivers)

السيناريوهات العشرية · التدفق الثماني · التنبيهات منفصلة عن الإيقاف (D-112114 — لا flip) · Gate 4.

## البدائل (Options Considered)

1. **اكتشاف آلي فوري** — مرفوض: لا بيانات فوترة أصلاً (§32 يحظر Billing Integration).
2. **مصالحة تلقائية للشذوذ** — مرفوض: "Controlled Remediation" و"Approval if Required" حرفياً.
3. **اعتماد السيناريوهات والتدفق توثيقياً** — مقبول: CAD-001..010 جاهزة.

## القرار (Decision) والمسوغة (Rationale)

اعتماد نموذج الاكتشاف (السيناريوهات العشرية والتدفق الثماني) توثيقياً — والمصالحة محكومة بالاعتماد — والتفعيل بعد Pipeline معتمد — التفصيل: [../finops/cost-anomaly-detection-specification.md](../finops/cost-anomaly-detection-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: لا مصالحة آلية بلا اعتماد — الاعتماديات مصرح بها. سلبية: بلا اكتشاف — الاستجابة توثيقية.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا تنبيهات فعلية.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../finops/cost-anomaly-detection-specification.md](../finops/cost-anomaly-detection-specification.md).
