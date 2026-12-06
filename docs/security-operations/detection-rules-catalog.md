# كتالوج قواعد الكشف — Detection Rules Catalog

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | كتالوج القواعد (D-111908 — §10.2) |
| **معرف الوثيقة** | MVB-PH11.1.19-D-111908 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## الغرض

توثيق قواعد الكشف المقترحة بمنطقها وشدتها — والحرفية الحاكمة — بجرد فعلي.

## النطاق

القواعد الاثنتا عشرية · الحرفية · الجسد.

## التفاصيل التقنية

### 1) القواعد (§10.2 — DET-001..012)

| Rule ID | Detection Scenario | Severity |
|---|---|---|
| DET-001 | Repeated Authentication Failures | Medium |
| DET-002 | Unusual Privilege Escalation | High |
| DET-003 | Unexpected Administrative Account | High |
| DET-004 | Access from Unusual Context | Medium |
| DET-005 | Suspicious Data Export | High |
| DET-006 | Unauthorized Tenant Access Attempts | Critical |
| DET-007 | Secrets Access Anomaly | High |
| DET-008 | Unexpected Infrastructure Changes | High |
| DET-009 | Suspicious Service-to-Service Activity | High |
| DET-010 | Audit Log Tampering Indicators | Critical |
| DET-011 | Unusual Deployment Activity | High |
| DET-012 | Repeated API Abuse Patterns | Medium |

### 2) الحرفية والاتساق

**"هذه قواعد مقترحة تحتاج إلى ضبطها واختبارها على بيانات واقعية مناسبة"** — والقواعد مربوطة بالأحداث EVT-001..010 (D-111904) والسيناريوهات ST-001..015 (D-111801) — وDET-006 (Unauthorized Tenant Access) بالCritical المتسقة مع Tenant Isolation السلفي (D-111721 — لا flip) وDET-010 (Audit Log Tampering) بسلاسل سلامة السجلات (LDW-008 — لا flip).

### 3) الجسد

**صفر قواعد منفذة** (Detection Rules: NOT IMPLEMENTED — فحص آلي — صفر SIEM) — ومكونات كل قاعدة بالحادية عشرية (D-111907) — والكتالوج إطار Gate 4 — والضبط بعد Baseline السجلات (D-111919).

## الاعتماديات

[detection-engineering-specification.md](detection-engineering-specification.md) — D-111907 · [security-event-taxonomy.md](security-event-taxonomy.md) — D-111904 · قرار ADR-111909.

## معايير القبول

AC-09 (إعداد Detection Rules Catalog) — الاثنتا عشرية بالحرفية والجسد الصفري.

## المراجع

- [../security/incident-response-plan.md](../security/incident-response-plan.md) — الاستجابة سلفاً · [security-alert-management.md](security-alert-management.md) — D-111910 · قرار ADR-111909.
