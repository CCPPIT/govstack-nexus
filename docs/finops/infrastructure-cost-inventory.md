# Infrastructure Cost Inventory — سجل تكاليف البنية التحتية

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل التكاليف (D-112102 — §5) |
| **معرف الوثيقة** | MVB-PH11.1.21-D-112102 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.21 — ضمن 11.1 |

## الغرض

توثيق سجل الموارد التي قد تنتج تكلفة — بجرد فعلي — **"هذا سجل مبدئي، ويجب تحديثه وفق البنية المعتمدة فعلياً"** (§5.1 حرفياً).

## النطاق

الموارد RES-001..012 · محركات التكلفة · المقابلة الحية.

## التفاصيل التقنية

### 1) سجل الموارد (§5.1 — RES-001..012)

| Resource ID | Resource | Cost Driver |
|---|---|---|
| RES-001 | Application Compute | CPU / Memory / Runtime |
| RES-002 | PostgreSQL | Instance / Storage / IOPS |
| RES-003 | Object Storage | GB / Requests |
| RES-004 | Redis | Memory / Instance |
| RES-005 | Message Broker | Throughput / Capacity |
| RES-006 | Load Balancer | Load Balancer Hours / Traffic |
| RES-007 | Network Egress | Data Transfer |
| RES-008 | Monitoring | Metrics / Logs |
| RES-009 | Backup Storage | Retained Data |
| RES-010 | CI/CD Runners | Execution Minutes |
| RES-011 | AI Inference | Tokens / Requests |
| RES-012 | Container Registry | Image Storage / Transfer |

### 2) المقابلة الحية (الجسد الفعلي)

- **RES-002 PostgreSQL**: nexus-postgres الحي بvolumes dev — بلا Instance/Storage/IOPS مدفوعة (compose محلي).
- **RES-004 Redis**: nexus-redis الحي — Memory محلي.
- **RES-001 Application Compute**: nexus-backend + nexus-celery + nexus-web — نسخة واحدة لكل خدمة (compose — فحص آلي).
- **RES-010 CI/CD Runners**: ci.yml الوحيد على GitHub-hosted runners — Execution Minutes بلا فواتير موثقة.
- **البقية (RES-003/005/006/007/008/009/011/012) تصورية**: لا Object Storage فعلياً (سلف مجمد — D-111605) · لا Message Broker خارج celery/RAM · لا Load Balancer · لا AI Inference (قدرات مستقبلية) — **صفر فواتير وحسابات سحابية** (فحص آلي — §32 يحظر "تشغيل موارد Cloud" و"إنشاء حسابات مالية أو سحابية" حرفياً).

### 3) قاعدة التحديث

السجل يتحدث فقط عند اعتماد بنية فعلية عبر البوابات — ولا يُحتسب أي مورد غير معتمد — والتحديث وفق [finops-architecture.md](finops-architecture.md) (FIN-001).

## الاعتماديات

[cloud-cost-model.md](cloud-cost-model.md) — D-112103 · [../engineering/infrastructure/compute-architecture.md](../engineering/infrastructure/compute-architecture.md) — D-111602 سلفاً · [../engineering/infrastructure/database-infrastructure.md](../engineering/infrastructure/database-infrastructure.md) — D-111606 سلفاً.

## معايير القبول

AC-03 (إنشاء Resource Inventory Specification — RES-001..012 بمحركات التكلفة والمقابلة الحية).

## المراجع

- [finops-architecture.md](finops-architecture.md) — D-112101 · [cost-allocation-specification.md](cost-allocation-specification.md) — D-112104 · قرار ADR-112102.
