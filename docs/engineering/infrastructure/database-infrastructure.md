# مواصفات بنية قواعد البيانات والمعالجة الخلفية — Database & Background Processing Infrastructure

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | بنية قاعدة البيانات (D-111606 — §10 و§11) |
| **معرف الوثيقة** | MVB-PH11.1.16-D-111606 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §28) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.16 — ضمن 11.1 |

## الغرض

توثيق بنية قاعدة البيانات (§10) والمعالجة الخلفية (§11) — بالحرفية الحاكمة: **"نموذج الاستضافة لم يعتمد بعد"** و**"لا يتم إدخال Redis أو Celery لمجرد وجودها ضمن Technology Stack محتمل"** — بجرد فعلي دقيق.

## النطاق

PostgreSQL والخيارات الأربعة · المتطلبات الاثنتا عشرية · HA · Redis وCelery وقاعدة التبني.

## التفاصيل التقنية

### 1) قاعدة البيانات الأساسية (§10.1-§10.3) والحرفية

**PostgreSQL** قاعدة البيانات المقترحة — **"لكن نموذج الاستضافة لم يعتمد بعد"** — والخيارات الأربعة (Self-Hosted · Managed · Private Cloud · Government Data Center) — والمتطلبات الاثنتا عشرية (Network Isolation · Authentication · Role-Based Access · Encryption · Connection Management · Backup · Restore · Monitoring · High Availability Assessment · Database Migration Governance · Data Retention · Audit Requirements) — **والجسد الحي**: nexus-postgres حي بالcompose (postgres:16-alpine — سلف CON المجمد) وinfrastructure/database/README + init/01-init.sql حية (سلف مبكرة) وPostgreSQL :memory: بالاختبارات (سلف D-111205 — فجوة PostgreSQL الموثقة) وMigration Governance سلفاً (D-111509) وBackup/Restore سلاسل DBE.

### 2) توافر قاعدة البيانات (§10.4) والحرفية الحاكمة

التقييم: Primary / Standby · Replication · Automated Failover · Read Replicas · Backup and Point-in-Time Recovery — **"لا ينبغي تفعيل كل هذه الخصائص دون تحديد RTO وRPO وAvailability Requirements"** — متسقة حرفياً مع حرفية RTO/RPO السلفية (§16.5 — D-111512 — "لا ينبغي تحديد قيم رقمية نهائية قبل دراسة..." — لا flip — الرباعية المنعّة).

### 3) Redis وCelery (§11) وقاعدة التبني الحاكمة — والجسد الدقيق

Redis لـ: Caching · Celery Broker · Temporary Data · Rate Limiting Support · Distributed Coordination — وCelery لـ: Email Notifications · Document Processing · Background Validation · Scheduled Jobs · Long-Running Tasks — والمتطلبات الثمانية (Private Network Access · Authentication · Memory Limits · Persistence Requirements · Availability Assessment · Monitoring · Queue Visibility · Retry Governance) — **والقاعدة الحاكمة: "لا يتم إدخال Redis أو Celery لمجرد وجودها ضمن Technology Stack محتمل"** و**"يجب تحديد Use Case يثبت الحاجة إلى Background Processing أو Shared Cache"** — **والجسد الدقيق**: nexus-redis وnexus-celery حاضران بالcompose (سلف CON المعتمد-باللصق — حاضران بالجرد بقراراته لا "لمجرد الوجود بالStack") و**Use Cases الخلفية غير منفذة بعد** (بلا مهام Celery حية — فحص آلي 84 py) — وRetry Governance سلفاً (D-111313 وD-111412 — لا flip).

## الاعتماديات

[../development-environment/database/](../development-environment/database/) — سلاسل DBE السلفية · [../development-environment/cicd/migration-governance.md](../development-environment/cicd/migration-governance.md) — D-111509 · قرار ADR-111606 وADR-111607.

## معايير القبول

AC-06 (تحديد Database Hosting Options) — الأربعة والاثنتا عشرية وقاعدة التبني بالجرد الدقيق.

## المراجع

- [../../../infrastructure/database/](../../../infrastructure/database/) — الحي (README + init/01-init.sql) · [backup-recovery-strategy.md](backup-recovery-strategy.md) — D-111614 · قرارا ADR-111606 وADR-111607.
