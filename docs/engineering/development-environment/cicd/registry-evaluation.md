# تقرير تقييم سجلات الـArtifacts — Registry Evaluation Report

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تقييم الـRegistry (D-111505 — §9) |
| **معرف الوثيقة** | MVB-PH11.1.15-D-111505 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## الغرض

توثيق تقييم خيارات تخزين الـArtifacts (§9) — **"يجب تقييم خيارات التخزين وفق منصة الاستضافة الفعلية"** — بالحرفية الحاكمة: **"لا يتم اختيار Registry قبل تحديد Hosting Strategy والقيود الأمنية والتشغيلية"** — بجرد فعلي.

## النطاق

الخيارات الأربعة · المعايير التسعة · الحالة.

## التفاصيل التقنية

### 1) الخيارات المرشحة (§9.1 — الأربعة)

GitHub Container Registry · Docker Hub Private Repositories · Cloud Provider Container Registry · Self-Hosted OCI-Compatible Registry — **والجسد: صفر Registry منشأ** (فحص آلي — §28: إنشاء Registry محظور) — وGitHub Actions فعلياً بالبنية (نمط توافق Hosting الحي — ci.yml).

### 2) معايير التقييم (§9.2 — التسعة)

| Criterion | Importance |
|---|---|
| Security | **Critical** |
| Access Control | **Critical** |
| OCI Compatibility | High |
| Immutable Artifacts | High |
| Retention Policies | High |
| Availability | High |
| Cost | Medium |
| Integration with CI | High |
| Geographic Availability | Context-Dependent |

— **والحرفية الحاكمة فوقها: "لا يتم اختيار Registry قبل تحديد Hosting Strategy والقيود الأمنية والتشغيلية"** — والقرار ADR-111506 (بعد Hosting Strategy — Tool Selection: PENDING).

## الاعتماديات

[container-image-strategy.md](container-image-strategy.md) — D-111504 · [deployment-security.md](deployment-security.md) — D-111513 (الأمن) · قرار ADR-111506.

## معايير القبول

AC-08 (تقييم Artifact Registry Options) — الأربعة والتسعة بالحرفية الحاكمة.

## المراجع

- [iac-assessment.md](iac-assessment.md) — Hosting Strategy · [acceptance-report.md](acceptance-report.md) — Registry PENDING (§29) · قرار ADR-111506.
