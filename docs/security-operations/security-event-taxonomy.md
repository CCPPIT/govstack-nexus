# تصنيف الأحداث الأمنية — Security Event Taxonomy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تصنيف الأحداث (D-111904 — §7) |
| **معرف الوثيقة** | MVB-PH11.1.19-D-111904 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## الغرض

توثيق الأحداث ذات الأهمية الأمنية وتصنيفها — والحرفية الحاكمة: **"ليس كل حدث أمني حادثاً مؤكداً؛ قد يكون الحدث طبيعياً أو إنذاراً كاذباً"** — بجرد فعلي.

## النطاق

الأحداث العشرية · التصنيفات · الحرفية.

## التفاصيل التقنية

### 1) الأحداث (§7 — EVT-001..010)

| Event ID | Event | Classification |
|---|---|---|
| EVT-001 | Failed Login | Authentication |
| EVT-002 | Privilege Change | Authorization |
| EVT-003 | Secret Access | Secrets |
| EVT-004 | Firewall Change | Infrastructure |
| EVT-005 | Suspicious API Activity | Application |
| EVT-006 | Large Data Export | Data Security |
| EVT-007 | New Administrative Account | Identity |
| EVT-008 | Unexpected Deployment | DevOps |
| EVT-009 | Unusual Service Communication | Network |
| EVT-010 | Audit Log Modification Attempt | Governance |

### 2) التصنيفات والاتساق السلفي

التصنيفات الثمانية (Authentication · Authorization · Secrets · Infrastructure · Application · Data Security · Identity · DevOps · Network · Governance) مربوطة بالسلاسل السلفية: Authentication/Authorization (D-111703/111704) · Secrets (D-111709 — Secret Access نمطaً) · Infrastructure (D-111714) · Data Security (Tenant Isolation — D-111721) · Governance (Audit Log Modification — سلامة السجلات — LDW-008) · DevOps (Unexpected Deployment — نمط CD السلفي D-111501) — لا flip.

### 3) الجسد

**"ليس كل حدث أمني حادثاً مؤكداً"** — والأحداث التصورية بلا جمع فعلي (صفر Collectors — §30 — فحص آلي) — والتصنيف إطار التطبيع (§8.1 — D-111905) والربط (Correlation — D-111905) عند التفعيل — وبوابات المراجعة (Gate 1 Scope Approval · Gate 4 Detection Engineering Review).

## الاعتماديات

[logging-architecture.md](logging-architecture.md) — D-111903 · [event-normalization-specification.md](event-normalization-specification.md) — D-111905 · قرار ADR-111908.

## معايير القبول

AC-04 (تحديد Event Taxonomy) — العشرية بالتصنيفات والحرفية.

## المراجع

- [../security/security-logging-specification.md](../security/security-logging-specification.md) — الأحداث السلفية · [detection-rules-catalog.md](detection-rules-catalog.md) — D-111908 · قرار ADR-111908.
