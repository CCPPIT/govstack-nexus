# مواصفات بنية Edge وإدارة الحركة — Edge Infrastructure Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | بنية Edge (D-111604 — §8) |
| **معرف الوثيقة** | MVB-PH11.1.16-D-111604 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §28) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.16 — ضمن 11.1 |

## الغرض

توثيق نقطة الدخول (§8) — Edge Layer — بجرد فعلي.

## النطاق

المكونات السبعة · المتطلبات التسعة · CDN وWAF.

## التفاصيل التقنية

### 1) طبقة Edge (§8.1) والمتطلبات (§8.2 — التسعة)

DNS · CDN · Web Application Firewall · DDoS Protection · TLS Termination · Reverse Proxy · Load Balancer — والمتطلبات: Secure TLS Configuration · Domain Management · Certificate Renewal · Request Routing · Rate Limiting · Request Size Limits · DDoS Protection Assessment · Access Logging · Security Event Logging — **والجسد**: صفر Edge فعلي (لا DNS فعلي ولا TLS Certificates ولا CDN — §27 حرفياً: "إعداد DNS فعلي" و"إصدار TLS Certificates" خارج النطاق — فحص آلي).

### 2) استراتيجية CDN (§8.3) والحرفية الحاكمة

الاستخدام المسموح: Static Assets · Public Images · Public Documentation · Cacheable Public Content — **والحرفية الحاكمة: "لكن يجب عدم تخزين بيانات المستخدمين أو البيانات الحكومية الحساسة في CDN Cache دون سياسة واضحة"** — متسقة حرفياً مع منع بيانات المواطنين السلفي (§10.4 — D-111506) وقاعدة الحساسات (LDW-008 سلفاً).

### 3) استراتيجية WAF (§8.4 — الستة)

OWASP Threat Coverage · Custom Security Rules · False Positive Management · Logging · Rate Limiting · Integration with Security Monitoring — واتساق سلاسل الأمن (OWASP سلفاً — CQ وتقارير الأمن) — والقرار ADR-111604 بعد Hosting Strategy (Stage 2 — §29).

## الاعتماديات

[network-architecture.md](network-architecture.md) — D-111603 · [../development-environment/cicd/deployment-security.md](../development-environment/cicd/deployment-security.md) — الأمن · قرار ADR-111604.

## معايير القبول

AC-04 (تحديد Edge Infrastructure Requirements) — السبعة والتسعة وحرفيتا CDN وWAF.

## المراجع

- [../devops/ci-architecture.md](../devops/ci-architecture.md) — سلف · [cloud-provider-evaluation.md](cloud-provider-evaluation.md) — D-111607 · قرار ADR-111604.
