# ADR-111712: معايير التشفير (Encryption Standards)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111712 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## السياق (Context)

§11.1 المخزن الخماسي و§11.2 المنقول الستة والحرفية: **"استخدام TLS بإعدادات آمنة، وتقييم mTLS للاتصالات الداخلية الحساسة"** — **والجسد الحي**: شبكة compose المحلية (بلا TLS فعلي — سلف CON المجمدة — §27: "إصدار TLS Certificates" خارج النطاق) وvolumes الحية (dev — بلا تشفير حجم) وHTTPS بقاعدة المسارات السلفية (§7.5 — D-111603).

## بيان المشكلة (Problem Statement)

أي معايير تشفير تُعتمد للمخزن والمنقول؟

## محددات القرار (Decision Drivers)

الحرفية (TLS آمن · mTLS تقييمياً) · Encryption مبدأ سلفي (§16.2 — D-111612) وSecrets Protection هدف (SEC-005) · حرفية §9.4 سلف 11.1.16 (Encryption at Rest/Transit بمتطلبات التخزين — لا flip) · §27.

## البدائل (Options Considered)

1. **TLS بسيط داخلياً بلا معايير** — مرفوض: "بإعدادات آمنة" مطلوبة — والتقييم mTLS للحساسة.
2. **بلا تشفير حجم إنتاجي** — مرفوض: Encryption at Rest بمتطلبات سلفية (§9.4 — D-111605 — لا flip).
3. **خوارزميات مخصصة** — مرفوض: المعايير القياسية فقط — والمنصة حكومية متعددة المتطلبات (§20.3 — Encryption Requirements).

## القرار (Decision) والمسوغة (Rationale)

معايير **TLS-الآمن-والفصل**: TLS بإعدادات آمنة قياسية للمنقول الستة — وتقييم mTLS للداخلية الحساسة (الحرفية) — والتشفير أثناء التخزين للخماسي (Database · Object · Backups · Sensitive Files · Volumes) — والخوارزميات القياسية بقرار المعايير المعتمد (نمط Cryptographic Governance — D-111720) — والتفصيل: [D-111711](../security/encryption-architecture.md).

## العواقب الأمنية (Security Consequences)

إيجابية: بيانات حكومية محمية بالتصميم — لا قنوات مكشوفة. سلبية: بلا TLS فعلي — dev محلي مجمد — التفعيل بالنشر.

## العواقب التشغيلية (Operational Consequences)

الشبكة الحية كما هي — التفعيل بالشهادات المعتمدة.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [D-111711](../security/encryption-architecture.md).
