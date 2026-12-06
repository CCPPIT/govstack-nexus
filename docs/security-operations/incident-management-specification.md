# مواصفة إدارة الحوادث — Security Incident Management Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | إدارة الحوادث (D-111911 — §13) |
| **معرف الوثيقة** | MVB-PH11.1.19-D-111911 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## الغرض

توثيق إدارة الحوادث "الأحداث التي تؤثر فعلياً أو يحتمل أن تؤثر على CIA" — بجرد فعلي.

## النطاق

الفئات الاثنتا عشرية · عوامل الشدة الثمانية · السجل السبعة عشرية.

## التفاصيل التقنية

### 1) الفئات (§13.1 — INC-001..012)

INC-001 Account Compromise · INC-002 Unauthorized Access · INC-003 Data Exposure · INC-004 Credential Leakage · INC-005 Malware Infection · INC-006 Infrastructure Compromise · INC-007 Supply Chain Compromise · INC-008 Denial of Service · INC-009 Privilege Abuse · INC-010 Audit Integrity Violation · INC-011 External Integration Compromise · INC-012 AI Agent Security Incident — **والتقاطعات السلفية الموثقة**: Credential Leakage فئة حوادث سلفية (D-111719 — لا flip) وAI Agent Security Incident بسطح أمن AI السلفي (D-111821 — لا flip) وAudit Integrity Violation بسلاسل LDW-008 — لا flip.

### 2) عوامل الشدة (§13.2 — الثمانية)

Business Impact · Data Sensitivity · Number of Affected Tenants · Service Availability · Privilege Level · Exploitability · Regulatory Impact · Recovery Complexity — **والجسد الحي**: صفر حوادث مسجلة (سجل فارغ منشأً — لا ادعاء — §30 "الادعاء بأن المنصة لديها SOC أو مراقبة أمنية فعالة" محظور حرفياً) — والفئات إطار التصنيف (المصفوفة — D-111913) عند التفعيل.

### 3) سجل الحادث (§13.3 — السبعة عشرية)

Incident ID · Title · Description · Detection Source · Detection Time · Affected Components · Affected Tenants · Severity · Incident Owner · Response Team · Evidence References · Timeline · Actions Taken · Recovery Status · Root Cause · Lessons Learned · Closure Approval — والسجل إطار Gate 6 وGate 8 (§31).

## الاعتماديات

[../security/incident-response-plan.md](../security/incident-response-plan.md) — D-111719 سلفاً · [incident-response-plan.md](incident-response-plan.md) — D-111912 · قرار ADR-111912.

## معايير القبول

AC-12 (توثيق Incident Management) — الفئات والعوامل والسجل بالتقاطعات السلفية.

## المراجع

- [incident-classification-matrix.md](incident-classification-matrix.md) — D-111913 · [security-runbook-catalog.md](security-runbook-catalog.md) — D-111915 · قرار ADR-111912.
