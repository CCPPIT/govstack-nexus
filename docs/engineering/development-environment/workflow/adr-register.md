# سجل قرارات سير العمل — Local Workflow ADR Register

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل قرارات سير العمل (LDW-014 — الخرج LDW-D14 · §20) |
| **معرف الوثيقة** | MVB-PH11.1.8-LDW-014 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.8 — ضمن 11.1 |

## الغرض

تسجيل قرارات سير العمل الاثني عشر بحالة §20 الحرفية (PROPOSED ×12) — بإزاحة معلنة عن معرفات §20 المعلنة حفاظاً على سلاسل المستودع المتمايزة — لا تعتبر معتمدة إلا بعد توثيق القرار ومراجعته والموافقة عليه (بوابة §25).

## النطاق

تسجيل قرارات §20 الاثني عشر — **"جميع القرارات في هذه الوثيقة PROPOSED"** (حرفياً) — بحالة "Proposed — Pending Approval (بوابة §25)".

## التفاصيل التقنية

### سجل القرارات الاثني عشر — الخريطة والوثائق التفصيلية

**الترقيم المعلن**: معرفات §20 (ADR-11181..11192) محجوزة فعلياً بسلسلة المرحلة 11.1.7 المسجلة (ADR-11181-environment-configuration .. ADR-11185-ci-container-build-strategy — بلا دمج ولا إعادة ترقيم) — فتُنفذ قرارات هذه المرحلة بإزاحة +5 إلى **ADR-11186..11197** بحفظ العدد والترتيب والموضوعات حرفياً — موثق بالسجل المركزي (C-39).

| ADR (المستودع) | القرار (§20) | الحالة | الوثيقة التفصيلية |
|---|---|---|---|
| ADR-11186 | Unified Developer Command Interface | **PROPOSED** | [developer-command-architecture.md](developer-command-architecture.md) |
| ADR-11187 | Development Profile Strategy | **PROPOSED** | [development-profiles.md](development-profiles.md) |
| ADR-11188 | Startup Orchestration Strategy | **PROPOSED** | [startup-orchestration-design.md](startup-orchestration-design.md) |
| ADR-11189 | Readiness Validation Strategy | **PROPOSED** | [service-readiness-specification.md](service-readiness-specification.md) |
| ADR-11190 | PowerShell Script Architecture | **PROPOSED** | [powershell-automation-specification.md](powershell-automation-specification.md) |
| ADR-11191 | Local Testing Workflow | **PROPOSED** | [testing-workflow-design.md](testing-workflow-design.md) |
| ADR-11192 | Logging and Diagnostics | **PROPOSED** | [logging-diagnostics-design.md](logging-diagnostics-design.md) |
| ADR-11193 | Safe Shutdown Strategy | **PROPOSED** | [shutdown-cleanup-design.md](shutdown-cleanup-design.md) |
| ADR-11194 | Port Management Strategy | **PROPOSED** | [port-management-register.md](port-management-register.md) |
| ADR-11195 | Developer Onboarding Workflow | **PROPOSED** | [developer-onboarding-guide.md](developer-onboarding-guide.md) |
| ADR-11196 | Monorepo Command Integration | **PROPOSED** | [developer-command-architecture.md](developer-command-architecture.md) |
| ADR-11197 | Error Recovery Strategy | **PROPOSED** | [error-recovery-specification.md](error-recovery-specification.md) |

### التوزيع والحوكمة

**PROPOSED ×12** — كل قرار بأقسامه الأحد عشر — السلسلة مستقلة عن سلاسل المراحل السابقة (1101..1120 · 11101..11115 · 11121..11136 · 1131..1139+1340..1350 · 1360..1379 · 1380..1399 · 1417..1436 · 11171..11185) — لا إعادة ترقيم ولا دمج — والتسوية المركزية: **C-39** و**D-52** ([repository-decisions.md](../../../architecture/repository/repository-decisions.md)).

## الاعتماديات

كل وثائق LDW-001..013/015 · السجل المركزي · بوابة §25 (LDW-015).

## معايير القبول

AC-17 (مراجعة جميع ADRs) — الاثنا عشر بحالتهم الحرفية PROPOSED.

## المراجع

- [local-workflow-readiness-report.md](local-workflow-readiness-report.md) — LDW-015 · [local-development-workflow.md](local-development-workflow.md) — LDW-001.
