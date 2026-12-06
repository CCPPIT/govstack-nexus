# سجل القرارات المعمارية — الخدمات المحلية (ADR Register)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل قرارات الخدمات المحلية (LS-018 — §20) |
| **معرف الوثيقة** | MVB-PH11.1.6-LS-018 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## الغرض

تسجيل قرارات §20 العشرين (ADR-LS-001..020) بسلسلة المستودع **ADR-1417..1436** — **"لا تعتبر ADR معتمدة إلا بعد توثيق القرار ومراجعته والموافقة عليه"** (عرف §20) — بحالة §20 الحرفية لكل قرار (Pending ×11 · Conditional ×2 · Proposed ×7).

## النطاق

### سجل القرارات العشرين — الحالة الحرفية §20 والوثائق التفصيلية

| ID (§20) | القرار | الحالة الحرفية | ADR المستودع | الوثيقة التفصيلية |
|---|---|---|---|---|
| ADR-LS-001 | Local Services Strategy | **Proposed** | ADR-1417-local-services-strategy | [local-services-architecture.md](local-services-architecture.md) |
| ADR-LS-002 | Redis Requirement | **Conditional** | ADR-1418-redis-requirement | [redis-architecture.md](redis-architecture.md) |
| ADR-LS-003 | Redis Usage Separation | Pending | ADR-1419-redis-usage-separation | [redis-architecture.md](redis-architecture.md) |
| ADR-LS-004 | Celery Requirement | **Conditional** | ADR-1420-celery-requirement | [worker-architecture.md](worker-architecture.md) |
| ADR-LS-005 | Task Scheduling Strategy | Pending | ADR-1421-task-scheduling-strategy | [scheduling-specification.md](scheduling-specification.md) |
| ADR-LS-006 | Local Email Testing Tool | Pending | ADR-1422-local-email-testing-tool | [email-testing-specification.md](email-testing-specification.md) |
| ADR-LS-007 | Object Storage Strategy | Pending | ADR-1423-object-storage-strategy | [object-storage-specification.md](object-storage-specification.md) |
| ADR-LS-008 | API Mocking Strategy | Pending | ADR-1424-api-mocking-strategy | [api-mocking-specification.md](api-mocking-specification.md) |
| ADR-LS-009 | Webhook Testing Strategy | Pending | ADR-1425-webhook-testing-strategy | [webhook-testing-specification.md](webhook-testing-specification.md) |
| ADR-LS-010 | Local Networking Strategy | Pending | ADR-1426-local-networking-strategy | [networking-specification.md](networking-specification.md) |
| ADR-LS-011 | Service Lifecycle Management | Pending | ADR-1427-service-lifecycle-management | [lifecycle-specification.md](lifecycle-specification.md) |
| ADR-LS-012 | Docker Compose Strategy | Pending | ADR-1428-docker-compose-strategy | [lifecycle-specification.md](lifecycle-specification.md) |
| ADR-LS-013 | Local Service Security | **Proposed** | ADR-1429-local-service-security | [security-specification.md](security-specification.md) |
| ADR-LS-014 | Health Check Strategy | **Proposed** | ADR-1430-health-check-strategy | [observability-specification.md](observability-specification.md) |
| ADR-LS-015 | Local Observability | Pending | ADR-1431-local-observability | [observability-specification.md](observability-specification.md) |
| ADR-LS-016 | Resource Management | Pending | ADR-1432-resource-management | [resource-requirements.md](resource-requirements.md) |
| ADR-LS-017 | Service Configuration | **Proposed** | ADR-1433-service-configuration | [configuration-specification.md](configuration-specification.md) |
| ADR-LS-018 | Local Development Profiles | **Proposed** | ADR-1434-local-development-profiles | [development-profiles.md](development-profiles.md) |
| ADR-LS-019 | Service Testing Strategy | **Proposed** | ADR-1435-service-testing-strategy | [testing-specification.md](testing-specification.md) |
| ADR-LS-020 | Service Readiness Criteria | **Proposed** | ADR-1436-service-readiness-criteria | [local-services-readiness-report.md](local-services-readiness-report.md) |

## التفاصيل التقنية

### ملاحظات التسجيل

- التسوية المركزية: **C-37** (معمارية الخدمات المحلية بجرد فعلي — الخمس الحاويات والتصنيف الشرطي) و**D-50** (حدود §24 الثلاثة عشر / NOT AUTHORIZED الخماسي) — [repository-decisions.md](../../../architecture/repository/repository-decisions.md).
- السلسلة ADR-1417..1436 مستقلة عن سلاسل المراحل السابقة (1101..1120 · 11101..11115 · 11121..11136 · 1131..1139+1340..1350 · 1360..1379 · 1380..1399) — لا إعادة ترقيم ولا دمج.
- "Conditional" الحالتان (002 · 004) حالتان حرفيتان من §20 — لا تُحسمان قبل معايير اعتمادهما (§5.4 الأربعة / حرفية §6.5).
- Proposed السبعة (001 · 013 · 014 · 017 · 018 · 019 · 020) قرارات مؤسسة بالجسد الفعلي — لا انتقال حالة بلا بوابة معتمدة (§25).

## الاعتماديات

كل وثائق LS-001..020 · السجل المركزي · بوابة §25 (LS-020).

## معايير القبول

AC-18 (القرارات مسجلة) — العشرون بحالتهم الحرفية.

## المراجع

- [compatibility-review.md](compatibility-review.md) — LS-019 · [local-services-readiness-report.md](local-services-readiness-report.md) — LS-020.
