# سجل القرارات المعمارية — بيئة قاعدة البيانات (ADR Register)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل قرارات بيئة قاعدة البيانات (DBE-018 — §21) |
| **معرف الوثيقة** | MVB-PH11.1.5-DBE-018 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## الغرض

تسجيل قرارات §21 العشرين (ADR-DB-001..020) بسلسلة المستودع **ADR-1380..1399** — **"لا تعتبر ADR معتمدة إلا بعد توثيق القرار ومراجعته والموافقة عليه"** (عرف §21) — بحالة §21 الحرفية لكل قرار (Pending ×13 · Proposed ×7).

## النطاق

القرارات §21 العشرون بحالتهم الحرفية — الربط بالسلسلة والوثائق التفصيلية.

## التفاصيل التقنية

### سجل القرارات العشرين — الحالة الحرفية §21 والوثائق التفصيلية

| ID (§21) | القرار | الحالة الحرفية | ADR المستودع | الوثيقة التفصيلية |
|---|---|---|---|---|
| ADR-DB-001 | PostgreSQL Version | Pending | ADR-1380-postgresql-version | [postgresql-runtime-specification.md](postgresql-runtime-specification.md) |
| ADR-DB-002 | Local Hosting Strategy | Pending | ADR-1381-local-hosting-strategy | [hosting-strategy.md](hosting-strategy.md) |
| ADR-DB-003 | Docker vs Native Windows | Pending | ADR-1382-docker-vs-native-windows | [hosting-strategy.md](hosting-strategy.md) |
| ADR-DB-004 | Database Management GUI | Pending | ADR-1383-database-management-gui | [database-tools-specification.md](database-tools-specification.md) |
| ADR-DB-005 | PostgreSQL Driver | Pending | ADR-1384-postgresql-driver | [django-connectivity-specification.md](django-connectivity-specification.md) |
| ADR-DB-006 | Database Naming Convention | **Proposed** | ADR-1385-database-naming-convention | [naming-convention.md](naming-convention.md) |
| ADR-DB-007 | Database Roles Strategy | **Proposed** | ADR-1386-database-roles-strategy | [access-control-specification.md](access-control-specification.md) |
| ADR-DB-008 | Development Database Isolation | **Proposed** | ADR-1387-development-database-isolation | [environment-isolation-specification.md](environment-isolation-specification.md) |
| ADR-DB-009 | Testing Database Strategy | **Proposed** | ADR-1388-testing-database-strategy | [testing-specification.md](testing-specification.md) |
| ADR-DB-010 | Connection Management | Pending | ADR-1389-connection-management | [connection-management-specification.md](connection-management-specification.md) |
| ADR-DB-011 | Environment Configuration | **Proposed** | ADR-1390-environment-configuration | [configuration-specification.md](configuration-specification.md) |
| ADR-DB-012 | Migration Governance | **Proposed** | ADR-1391-migration-governance | [migration-governance.md](migration-governance.md) |
| ADR-DB-013 | Backup Strategy | Pending | ADR-1392-backup-strategy | [backup-policy.md](backup-policy.md) |
| ADR-DB-014 | Restore Strategy | Pending | ADR-1393-restore-strategy | [restore-policy.md](restore-policy.md) |
| ADR-DB-015 | Database Security | Pending | ADR-1394-database-security | [security-specification.md](security-specification.md) |
| ADR-DB-016 | Monitoring Strategy | Pending | ADR-1395-monitoring-strategy | [monitoring-specification.md](monitoring-specification.md) |
| ADR-DB-017 | Test Data Strategy | **Proposed** | ADR-1396-test-data-strategy | [testing-specification.md](testing-specification.md) |
| ADR-DB-018 | Database Access Policy | Pending | ADR-1397-database-access-policy | [access-control-specification.md](access-control-specification.md) |
| ADR-DB-019 | SSL/TLS Strategy | Pending | ADR-1398-ssl-tls-strategy | [security-specification.md](security-specification.md) |
| ADR-DB-020 | Local Database Operations | Pending | ADR-1399-local-database-operations | [windows-workflow.md](windows-workflow.md) |

## ملاحظات التسجيل

- التسوية المركزية: **C-36** (معمارية بيئة القاعدة بجرد فعلي — compose + :memory: عزل حاسم) و**D-49** (حدود §25 الستة عشر / NOT AUTHORIZED الثلاثي) — [repository-decisions.md](../../../architecture/repository/repository-decisions.md).
- السلسلة ADR-1380..1399 مستقلة عن سلاسل المراحل السابقة (1101..1120 · 11101..11115 · 11121..11136 · 1131..1139+1340..1350 · 1360..1379) — لا إعادة ترقيم ولا دمج.
- Proposed السبعة (006..009 · 011 · 012 · 017) قرارات مؤسسة بالجسد الفعلي القائم — لا انتقال حالة بلا بوابة معتمدة (§26).

## الاعتماديات

كل وثائق DBE-001..020 · السجل المركزي · بوابة §26 (DBE-020).

## معايير القبول

تسجيل القرارات العشرين بحالتهم الحرفية — خدمة AC-20 مع DBE-020 — المرجع: [database-readiness-report.md](database-readiness-report.md).

## المراجع

- [compatibility-audit-plan.md](compatibility-audit-plan.md) — DBE-019 · [database-readiness-report.md](database-readiness-report.md) — DBE-020.
