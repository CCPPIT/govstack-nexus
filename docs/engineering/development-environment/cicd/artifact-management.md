# مواصفات إدارة مخرجات البناء — Artifact Management Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | إدارة الـArtifacts (D-111503 — §7) |
| **معرف الوثيقة** | MVB-PH11.1.15-D-111503 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## الغرض

توثيق إدارة الـArtifacts (§7) — **"Artifact هو ناتج عملية Build يمكن تخزينه والتحقق منه واستخدامه لاحقاً في Release أو Deployment"** — بجرد فعلي.

## النطاق

الأمثلة السبعة · المتطلبات التسعة · الهوية الثلاثية عشر · عدم القابلية للتغيير.

## التفاصيل التقنية

### 1) الأمثلة والمتطلبات (§7.1 — السبعة و§7.2 — التسعة)

Frontend Build Output · Backend Deployment Package · Docker Container Image · Static Assets · OpenAPI Contract Bundle · SBOM · Release Metadata — والمتطلبات: Artifact Naming · Versioning · **Immutable Storage** · Integrity · Retention · Access Control · Traceability · Promotion · Cleanup Policy — والجسد: صفر Artifacts منشأة (فحص آلي — §28: إنشاء Registry محظور) — والعقود الحية (api-v1.yaml) مرشح OpenAPI Contract Bundle نمطاً.

### 2) هوية الـArtifact (§7.3 — الحقول الثلاثة عشر)

Artifact ID · Project Name · Component (Frontend / Backend) · Version · **Commit SHA** (مصدر التغيير) · Build ID · Build Timestamp · Runtime Version · Dependency Lockfile · Checksum · SBOM Reference — **والتتبع الحاكم (CD-009 — Release Traceability) يتحقق بالحقول (Commit SHA · Build ID · Checksum)** — متسق مع حقول النتائج السلفية (§13.3 — D-111410).

### 3) مبدأ عدم القابلية للتغيير (§7.4) والقاعدة الأساسية

**"بعد اعتماد Artifact، يجب ألا يتم استبدال محتواه بصمت"** — والخيارات الثلاثة عند المشكلة (رفض الـArtifact · إنشاء جديد · إيقاف Promotion) بسجل التدقيق — **والقاعدة الأساسية الحاكمة: "لا ينبغي إعادة بناء نسخة مختلفة من الكود عند نقلها من Staging إلى Production؛ يجب ترقية نفس Artifact الذي تم التحقق منه"** — متسقة مع حرفية العزل السلفية وقاعدة الترقية (§11.1).

## الاعتماديات

[build-strategy.md](build-strategy.md) — D-111502 · [registry-evaluation.md](registry-evaluation.md) — D-111505 · قرار ADR-111505.

## معايير القبول

AC-05 (تحديد Artifact Metadata) — الحقول الثلاثة عشر · AC-06 (تحديد Artifact Integrity Requirements) — التسعة والقاعدة الأساسية.

## المراجع

- [container-image-strategy.md](container-image-strategy.md) — D-111504 · [acceptance-report.md](acceptance-report.md) — §27 · قرار ADR-111505.
