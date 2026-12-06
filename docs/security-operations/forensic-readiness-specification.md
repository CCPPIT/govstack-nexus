# مواصفة الجاهزية الجنائية الرقمية — Digital Forensics Readiness Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | الجاهزية الجنائية (D-111916 — §17) |
| **معرف الوثيقة** | MVB-PH11.1.19-D-111916 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## الغرض

تصميم المنصة بحيث تسمح بجمع الأدلة الأمنية وتحليلها عند الحاجة — والحرفية الحاكمة — بجرد فعلي.

## النطاق

المصادر التسعة · السلامة الثمانية · Chain of Custody.

## التفاصيل التقنية

### 1) مصادر الأدلة (§17.1 — التسعة)

Application Logs · Authentication Logs · API Access Logs · Database Audit Records · Infrastructure Logs · Deployment Records · Network Telemetry · Object Storage Access Logs · Security Alerts — **والجسد الحي**: المصادر التصورية مقابلة بالجرد الفعلي المحدود (لا Network Telemetry فعلياً ولا Object Storage — سلف 11.1.16 المجمد — فحص آلي — وDatabase Audit بنمط nexus-postgres الحي) — والجمع الفعلي محظور ("جمع أدلة جنائية من أنظمة خارجية" — §30 حرفياً).

### 2) سلامة الأدلة (§17.2 — الثمانية) وChain of Custody (§17.3 — الستة)

Evidence Identification · Timestamp Preservation · Access Control · Integrity Verification · Chain of Custody · Evidence Retention · Secure Transfer · Authorized Access — وCustody (من جمع الدليل؟ متى؟ أين حُفظ؟ من وصل إليه؟ هل نُقل؟ هل تحققت سلامته؟) — **والحرفية الحاكمة: "يجب عدم تعديل الدليل الأصلي أثناء التحليل متى كان ذلك ممكناً"** — والاتساق السلفي (Immutable Audit Records وTamper-Evident — نمط STRIDE Repudiation — D-111803 — وTimestamps الموثوقة — لا flip).

## الاعتماديات

[evidence-management-policy.md](evidence-management-policy.md) — D-111917 · [../security/security-logging-specification.md](../security/security-logging-specification.md) — السجلات سلفاً · قرار ADR-111916.

## معايير القبول

AC-17 (توثيق Forensic Readiness) — التسعة والثمانية والستة بالحرفية.

## المراجع

- [security-runbook-catalog.md](security-runbook-catalog.md) — Evidence Preservation · [incident-response-plan.md](incident-response-plan.md) — D-111912 · قرار ADR-111916.
