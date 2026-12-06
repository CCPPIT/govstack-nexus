# سجل قرارات معمارية بيئة التطوير (ADR Register)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل قرارات معمارية بيئة التطوير |
| **معرف الوثيقة** | MVB-PH11.1-DEA-014 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 (الأب معتمد ببوابة §26) |

## الغرض

خريطة قرارات المرحلة الخمسة عشر (§17) — **"كل ADR في هذه المرحلة يمثل قراراً مقترحاً حتى تتم مراجعته واعتماده"** (§17 حرفياً) — بالبنية الحرفية الموحدة (Context / Problem / Decision Drivers / Alternatives / Proposed Decision / Consequences / Risks + الآثار الثلاثة / Approval Status).

## النطاق

سجل ADR-11101..11115 بمستنداته التفصيلية — وفق عرف المستودع السجلين المتكاملين (docs/decisions/README.md).

## التفاصيل التقنية

### جدول السجل (§17 حرفياً)

| القرار | العنوان | الوثيقة التفصيلية | الحالة |
|---|---|---|---|
| ADR-11101 | Development Environment Architecture | [DEA-001](development-environment-architecture.md) | Proposed — Pending Approval (بوابة §22) |
| ADR-11102 | Windows Development Support | [DEA-002](workstation-architecture.md) | Proposed — Pending Approval (بوابة §22) |
| ADR-11103 | Linux Compatibility Strategy | [DEA-002](workstation-architecture.md) | Proposed — Pending Approval (بوابة §22) |
| ADR-11104 | Frontend Runtime Strategy | [DEA-003](frontend-environment-specification.md) | Proposed — Pending Approval (بوابة §22) |
| ADR-11105 | Backend Runtime Strategy | [DEA-004](backend-environment-specification.md) | Proposed — Pending Approval (بوابة §22) |
| ADR-11106 | Python Environment Isolation | [DEA-004](backend-environment-specification.md) | Proposed — Pending Approval (بوابة §22) |
| ADR-11107 | Monorepo Development Strategy | [DEA-013](target-directory-structure.md) | Proposed — Pending Approval (بوابة §22) |
| ADR-11108 | Local Database Strategy | [DEA-005](database-environment-specification.md) | Proposed — Pending Approval (بوابة §22) |
| ADR-11109 | Docker Adoption Strategy | [DEA-007](docker-architecture.md) | Proposed — Pending Approval (بوابة §22) |
| ADR-11110 | Local Service Dependencies | [DEA-006](local-services-architecture.md) | Proposed — Pending Approval (بوابة §22) |
| ADR-11111 | API Development Strategy | [DEA-008](api-development-architecture.md) | Proposed — Pending Approval (بوابة §22) |
| ADR-11112 | Environment Isolation Strategy | [DEA-009](environment-isolation-model.md) | Proposed — Pending Approval (بوابة §22) |
| ADR-11113 | Development Security Baseline | [DEA-011](development-security-baseline.md) | Proposed — Pending Approval (بوابة §22) |
| ADR-11114 | Developer Workflow | [DEA-010](developer-workflow.md) | Proposed — Pending Approval (بوابة §22) |
| ADR-11115 | Development Documentation | [DEA-001](development-environment-architecture.md) | Proposed — Pending Approval (بوابة §22) |

### الملفات الفعلية (docs/decisions/)

ADR-11101-development-environment-architecture · ADR-11102-windows-development-support · ADR-11103-linux-compatibility-strategy · ADR-11104-frontend-runtime-strategy · ADR-11105-backend-runtime-strategy · ADR-11106-python-environment-isolation · ADR-11107-monorepo-development-strategy · ADR-11108-local-database-strategy · ADR-11109-docker-adoption-strategy · ADR-11110-local-service-dependencies · ADR-11111-api-development-strategy · ADR-11112-environment-isolation-strategy · ADR-11113-development-security-baseline · ADR-11114-developer-workflow · ADR-11115-development-documentation.

### التسجيل المركزي

قرار المرحلة **C-31** (المعمارية الموحدة بجرد فعلي) والمؤجل **D-44** (لا تنفيذ قبل الاعتماد — §21 حرفياً) مسجلان بـ[السجل المركزي](../../architecture/repository/repository-decisions.md) بعد C-30/D-43 — والاعتماد الرسمي للقرارات يمر بالسجل الأول (عرف docs/decisions/README.md).

## الاعتماديات

كل وثائق DEA-001..015 · سجل ADR-1101..1120 (المرحلة 11) · السجل المركزي.

## معايير القبول

- **AC-14**: توثيق ADRs — الجدول الخمستعشري أعلاه بملفاته الفعلية.
- كل قرار Proposed — لا انتقال حالة بلا بوابة معتمدة.

## المراجع

1. [فهرس قرارات البنية](../../decisions/README.md) — السجلان المتكاملان.
2. سلسلة ADR-1101..1120 (المرحلة 11 — docs/decisions/).
