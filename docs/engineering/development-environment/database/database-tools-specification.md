# مواصفة أدوات إدارة قاعدة البيانات — Database Tools Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة الأدوات (DBE-004 — §10) |
| **معرف الوثيقة** | MVB-PH11.1.5-DBE-004 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## الغرض

توثيق أدوات الإدارة الثلاث (§10) — **Database Management Tool: PENDING DECISION (§1)** — دون تثبيت pgAdmin أو DBeaver (§25 حصراً).

## النطاق

psql وpgAdmin وDBeaver باستخداماتها + جدول الاختيار §10.4 — بجرد فعلي.

## التفاصيل التقنية

### 1) الأدوات الثلاث — الاستخدامات الحرفية والتقييم

| الأداة | الاستخدامات (§10 حرفياً) | الفئة (§10.4) | القرار | الجسد الفعلي |
|---|---|---|---|---|
| psql | الاتصال · تنفيذ SQL · مراجعة القواعد · إدارة الأدوار · تشخيص الاتصال · مهام النسخ والاستعادة | CLI | **Recommended** | ضمن صورة postgres:16-alpine (docker exec) — لا تثبيت مضيف (§25) |
| pgAdmin | Database Inspection · Query Execution · Role Management · Connection Management · Schema Inspection | PostgreSQL GUI | Candidate | غير مثبتة — لا حاوية لها بcompose |
| DBeaver | SQL Editor · Schema Navigation · Data Inspection · Database Connections · Query Analysis | Multi-Database GUI | Candidate | غير مثبتة |

**"يفضل اختيار أداة رسومية رئيسية واحدة لتجنب ازدواجية الأدوات دون فائدة"** (§10.4 حرفياً) — القرار الرسومي: ADR-1383 (Pending) بمعايير §4.2 التسعة — psql القياسية أساس التشخيص بكل الحالات.

### 2) مبادئ الاختيار (§4.2) المطبقة على الأدوات

Compatibility · Security · Maintenance · Reliability · Developer Experience · **Windows Support** · Documentation Quality · Operational Complexity · Cost of Ownership — والتقييم الموحد بخطة [compatibility-audit-plan.md](compatibility-audit-plan.md).

### 3) الحدود

لا تثبيت pgAdmin/DBeaver (§25 حرفياً) · لا إضافة حاوية إدارة بcompose · psql عبر الحاوية القائمة فقط عند الحاجة التشخيصية.

## الاعتماديات

[hosting-strategy.md](hosting-strategy.md) · [windows-workflow.md](windows-workflow.md) · قراري ADR-1383 · [../database-environment-specification.md](../database-environment-specification.md).

## معايير القبول

AC-05 (أدوات الإدارة مقيَّمة) — الثلاث بفئاتها الحرفية ومبدأ الأداة الواحدة.

## المراجع

- [monitoring-specification.md](monitoring-specification.md) — DBE-016 (التشخيص) · [database-readiness-report.md](database-readiness-report.md) — DBE-020.
