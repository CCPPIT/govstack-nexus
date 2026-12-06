# مصفوفة تصنيف الحوادث — Security Incident Classification Matrix

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مصفوفة التصنيف (D-111913 — §13.2) |
| **معرف الوثيقة** | MVB-PH11.1.19-D-111913 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## الغرض

توثيق نموذج شدة الحوادث بالعوامل الثمانية — بجرد فعلي.

## النطاق

العوامل الثمانية · مستويات الشدة · الاتساق.

## التفاصيل التقنية

### 1) العوامل (§13.2 — الثمانية) والمستويات

Business Impact · Data Sensitivity · Number of Affected Tenants · Service Availability · Privilege Level · Exploitability · Regulatory Impact · Recovery Complexity — والمستويات بمواءمة الشدة الخماسية (Critical · High · Medium · Low · Informational — §12.2 — D-111910) — **والجسد الحي**: صفر حوادث مصنفة فعلياً (السجل فارغ — لا ادعاء — §30) — والمصفوفة إطار التصنيف عند أول حادث مستقبلي (بوابة §31).

### 2) الاتساق السلفي

الشدة الخماسية متسقة حرفياً مع مصفوفة المخاطر السلفية (§10.2 — D-111807 — "هذه مصفوفة تخطيطية أولية، ويجب اعتماد تعريفات الاحتمالية والتأثير وحدود التصعيد رسمياً" — لا flip — والتطابق الموضوعي) وحرفية منع قبول Critical ("لا يجوز قبول مخاطر Critical دون موافقة الجهة المخولة" — D-111807 — لا flip) — وRegulatory Impact بالحوكمة الحكومية السلفية (D-111720) وAffected Tenants بTenant Isolation (D-111721 — لا flip).

## الاعتماديات

[incident-management-specification.md](incident-management-specification.md) — D-111911 · [../security-testing/threat-risk-register.md](../security-testing/threat-risk-register.md) — المصفوفة السلفية · قرار ADR-111912.

## معايير القبول

AC-13 (اعتماد Incident Severity Model) — الثمانية بالاتساق السلفي.

## المراجع

- [security-alert-management.md](security-alert-management.md) — الشدة الخماسية · [../security/risk-register.md](../security/risk-register.md) — السلف · قرار ADR-111912.
