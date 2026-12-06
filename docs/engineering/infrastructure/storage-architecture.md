# مواصفات معمارية التخزين — Storage Architecture Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية التخزين (D-111605 — §9) |
| **معرف الوثيقة** | MVB-PH11.1.16-D-111605 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §28) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.16 — ضمن 11.1 |

## الغرض

توثيق بنية التخزين (§9) — بالحرفية الحاكمة: **"لا ينبغي تخزين ملفات المستخدمين داخل Application Container Filesystem باعتباره تخزيناً دائماً"** — بجرد فعلي.

## النطاق

الفئات الست · متطلبات المنصة · الاستراتيجية والمتطلبات الحادية عشرية.

## التفاصيل التقنية

### 1) فئات التخزين (§9.1 — الستة) واحتياجات المنصة (§9.2 — التسعة)

Relational Database · Object Storage · Block Storage · File Storage · Cache Storage · Backup Storage — واحتياجات المنصة: Building Block Documentation · Software Product Documentation · Compliance Evidence · Product Images · Architecture Diagrams · API Specifications · Assessment Attachments · Release Artifacts · Audit Evidence — **والجسد الحي**: PostgreSQL وRedis حاضران (compose — سلف CON) وinfrastructure/storage وinfrastructure/database وinfrastructure/cache placeholders سلفية (README) و01-init.sql حي (database/init) و**صفر Object Storage فعلي** (لا S3 ولا MinIO — §27: "إنشاء Object Storage" خارج النطاق — فحص آلي).

### 2) خيارات Object Storage (§9.3 — الأربعة)

Cloud Object Storage · S3-Compatible Storage · Self-Hosted Object Storage · Managed Storage Service — والتقييم بعد Hosting Strategy (قرار ADR-111605 — PENDING نمطاً).

### 3) متطلبات التخزين (§9.4 — الحادية عشرية) والحرفية

Private by Default · Controlled Upload · File Type Validation · File Size Limits · Malware Scanning Assessment · Encryption at Rest · Encryption in Transit · Access Control · Versioning · Retention Policies · Lifecycle Management — **والحرفية الحاكمة: "لا ينبغي تخزين ملفات المستخدمين داخل Application Container Filesystem باعتباره تخزيناً دائماً"** — **والجسد الحي**: volumes بcompose للحاويات (نمط dev — سلف CON) مؤقتة لا دائمة — وPrivate-by-Default اتساقاً مع القوالب الآمنة (environments سلفاً).

## الاعتماديات

[artifact-management.md](../development-environment/cicd/artifact-management.md) — الـArtifacts سلفاً · [database-infrastructure.md](database-infrastructure.md) — D-111606 · قرار ADR-111605.

## معايير القبول

AC-05 (تحديد Storage Architecture) — الستة والتسعة والحادية عشرية بالحرفية.

## المراجع

- [../../../infrastructure/storage/](../../../infrastructure/storage/) — السلف · [infrastructure-architecture.md](infrastructure-architecture.md) — الطبقة · قرار ADR-111605.
