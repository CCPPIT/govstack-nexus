# سجل القرارات المعمارية — بيئة الـBackend (ADR Register)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل قرارات بيئة الـBackend (BE-018 — §21) |
| **معرف الوثيقة** | MVB-PH11.1.4-BE-018 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## الغرض

تسجيل قرارات §21 العشرين (ADR-BE-001..020) بسلسلة المستودع **ADR-1360..1379** — **"لا تعتبر ADR معتمدة إلا بعد توثيق القرار ومراجعته والموافقة عليه"** (عرف §21 حرفي) — وبحالة §21 الحرفية لكل قرار (Pending ×14 · Proposed ×6).

## النطاق

القرارات §21 العشرون بحالتهم الحرفية — الربط بالسلسلة والوثائق التفصيلية.

## التفاصيل التقنية

### سجل القرارات العشرين — الحالة الحرفية §21 والوثائق التفصيلية

| ID (§21) | القرار | الحالة الحرفية | ADR المستودع | الوثيقة التفصيلية |
|---|---|---|---|---|
| ADR-BE-001 | Python Version | Pending | ADR-1360-python-version-strategy | [python-runtime-specification.md](python-runtime-specification.md) |
| ADR-BE-002 | Python Version Manager | Pending | ADR-1361-python-version-manager | [python-runtime-specification.md](python-runtime-specification.md) |
| ADR-BE-003 | Virtual Environment Strategy | **Proposed** | ADR-1362-virtual-environment-strategy | [virtual-environment-specification.md](virtual-environment-specification.md) |
| ADR-BE-004 | Dependency Manager | Pending | ADR-1363-dependency-manager | [dependency-management-specification.md](dependency-management-specification.md) |
| ADR-BE-005 | Django Version | Pending | ADR-1364-django-version | [django-environment-specification.md](django-environment-specification.md) |
| ADR-BE-006 | DRF Version | Pending | ADR-1365-drf-version | [drf-environment-specification.md](drf-environment-specification.md) |
| ADR-BE-007 | Django Settings Structure | **Proposed** | ADR-1366-django-settings-structure | [django-environment-specification.md](django-environment-specification.md) |
| ADR-BE-008 | Backend Module Structure | **Proposed** | ADR-1367-backend-module-structure | [backend-structure-specification.md](backend-structure-specification.md) |
| ADR-BE-009 | DDD Boundary Strategy | Pending | ADR-1368-ddd-boundary-strategy | [ddd-compatibility-specification.md](ddd-compatibility-specification.md) |
| ADR-BE-010 | API Documentation Strategy | Pending | ADR-1369-api-documentation-strategy | [drf-environment-specification.md](drf-environment-specification.md) |
| ADR-BE-011 | PostgreSQL Driver | Pending | ADR-1370-postgresql-driver | [database-connectivity-specification.md](database-connectivity-specification.md) |
| ADR-BE-012 | Testing Framework | Pending | ADR-1371-testing-framework | [testing-specification.md](testing-specification.md) |
| ADR-BE-013 | Linting and Formatting | **Proposed** | ADR-1372-linting-and-formatting | [code-quality-specification.md](code-quality-specification.md) |
| ADR-BE-014 | Type Checking | Pending | ADR-1373-type-checking | [code-quality-specification.md](code-quality-specification.md) |
| ADR-BE-015 | Environment Variables | **Proposed** | ADR-1374-environment-variables | [configuration-specification.md](configuration-specification.md) |
| ADR-BE-016 | Logging Strategy | Pending | ADR-1375-logging-strategy | [logging-specification.md](logging-specification.md) |
| ADR-BE-017 | Background Jobs | Pending | ADR-1376-background-jobs | [background-processing-assessment.md](background-processing-assessment.md) |
| ADR-BE-018 | Redis Requirement | Pending | ADR-1377-redis-requirement | [background-processing-assessment.md](background-processing-assessment.md) |
| ADR-BE-019 | Security Configuration | Pending | ADR-1378-security-configuration | [backend-security-specification.md](backend-security-specification.md) |
| ADR-BE-020 | Windows Developer Workflow | **Proposed** | ADR-1379-windows-developer-workflow | [developer-workflow.md](developer-workflow.md) |

## ملاحظات التسجيل

- التسوية المركزية: **C-35** (معمارية بيئة الخلفية بجرد فعلي — Modular Monolith + DDD مطبَّق) و**D-48** (حدود §25 الستة عشر / NOT AUTHORIZED الثلاثي) — [repository-decisions.md](../../../architecture/repository/repository-decisions.md).
- السلسلة ADR-1360..1379 مستقلة عن سلاسل المراحل السابقة (1101..1120 · 11101..11115 · 11121..11136 · 1131..1139+1340..1350) — لا إعادة ترقيم ولا دمج.
- Proposed الستة (003 · 007 · 008 · 013 · 015 · 020) قرارات مؤسسة بالجسد الفعلي القائم — لا انتقال حالة بلا بوابة معتمدة (§26).

## الاعتماديات

كل وثائق BE-001..020 · السجل المركزي · بوابة §26 (BE-020).

## معايير القبول

AC-19 (القرارات المعمارية مسجلة) — العشرون بحالتهم الحرفية.

## المراجع

- [backend-readiness-report.md](backend-readiness-report.md) — BE-020 · [compatibility-audit-plan.md](compatibility-audit-plan.md) — BE-019.
