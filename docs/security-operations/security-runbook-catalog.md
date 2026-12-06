# كتالوج إجراءات التشغيل — Security Runbook Catalog

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | كتالوج Runbooks (D-111915 — §16) |
| **معرف الوثيقة** | MVB-PH11.1.19-D-111915 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## الغرض

توثيق أدلة التعامل المنظم مع السيناريوهات الأمنية — بجرد فعلي.

## النطاق

السيناريوهات الاثنتا عشرية · الهيكل الاثنا عشرية · الجسد.

## التفاصيل التقنية

### 1) السيناريوهات (§16 — RB-001..012)

RB-001 Suspected Account Compromise · RB-002 Leaked API Credential · RB-003 Unauthorized Privilege Change · RB-004 Suspicious Data Export · RB-005 Database Security Incident · RB-006 Infrastructure Compromise · RB-007 Malware Detection · RB-008 DDoS Incident · RB-009 External Provider Compromise · RB-010 Suspicious AI Tool Invocation · RB-011 Audit Log Integrity Incident · RB-012 Backup Integrity Failure — **والتقاطعات السلفية الموثقة**: Leaked API Credential بنمط Credential Leakage السلفي (D-111719) وSuspicious AI Tool Invocation بسطح أمن AI السلفي (D-111821) وBackup Integrity Failure بنمط Backup Integrity Verification السلفي (D-111614) وDatabase Security Incident بسلاسل أمن البيانات (D-111813) — لا flip.

### 2) الهيكل (§16 — الاثنا عشرية)

Purpose · Trigger Conditions · Severity Criteria · Initial Validation · Required Permissions · Containment Actions · Evidence Preservation · Escalation Path · Recovery Steps · Verification · Communication Requirements · Closure Criteria — **والجسد الفارق**: الإجراءات تصورية حصراً (لا عزل خوادم ولا تعطيل حسابات ولا حظر IP فعلية — فحص آلي — §30 يحظرها حرفياً — Required Permissions بالصلاحيات المؤجلة — D-111708 — لا flip) — وRunbook Coverage KPI (D-111919) يقيس الجاهزية عند التفعيل.

## الاعتماديات

[incident-response-plan.md](incident-response-plan.md) — D-111912 · [../security/incident-response-plan.md](../security/incident-response-plan.md) — Break-glass السلفي · قرار ADR-111915.

## معايير القبول

AC-16 (إعداد Runbook Catalog) — الاثنتا عشرية بالهيكل والتقاطعات.

## المراجع

- [incident-response-team-raci.md](incident-response-team-raci.md) — D-111914 · [forensic-readiness-specification.md](forensic-readiness-specification.md) — D-111916 · قرار ADR-111915.
