# مواصفات أمن خطوط البناء والنشر — CI/CD Security Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | أمن CI/CD (D-111717 — §17) |
| **معرف الوثيقة** | MVB-PH11.1.17-D-111717 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## الغرض

توثيق تأمين سلسلة البناء والاختبار والنشر (§17) — والحرفية الحاكمة: **"يجب تفضيل Workload Federation أو آليات المصادقة قصيرة العمر عند دعمها، بدلاً من تخزين Cloud Credentials ثابتة وطويلة العمر في متغيرات Pipeline"** — بجرد فعلي.

## النطاق

الضوابط العشرة · الهوية · الـArtifacts · سلاسل التوريد.

## التفاصيل التقنية

### 1) أمن الـPipeline (§17.1 — العشرة) والهوية (§17.2)

Least-Privilege Pipeline Permissions · Protected Branches · Mandatory Code Review · Secret Scanning · Dependency Scanning · SAST · IaC Scanning · Container Image Scanning · Artifact Integrity · Deployment Approval — **والحرفية فوقها: "يجب تفضيل Workload Federation أو آليات المصادقة قصيرة العمر عند دعمها، بدلاً من تخزين Cloud Credentials ثابتة وطويلة العمر في متغيرات Pipeline"** — **متسقة حرفياً مع سلاسل السلف (Least Privilege CI والفصل الخماسي — D-111414 · الأسرار الستة المحظورة — D-111513 · أعمال الأمان العشرية — لا flip — التقاطعات موثقة)**.

### 2) أمن الـArtifacts وسلاسل التوريد (§17.3 — الستة و§17.4 — الستة)

إنشاء Artifact قابل للتتبع · حفظ Build Metadata · استخدام Checksums أو Signatures عند الحاجة · حماية Artifact Registry · ربط الإصدارات بعمليات البناء · **"منع نشر Artifact غير معتمد"** — وSBOM · SLSA Framework · Artifact Signing · Provenance · Dependency Integrity · Build Isolation — **متسقة حرفياً مع سلاسل السلف (الحقول الثلاثة عشر — D-111503 · عدم القابلية للتغيير — §7.4 · SBOM بقرار DEP-011 · "لا يعني إدراج هذه الأدوات اعتمادها" — D-111513 — لا flip)**.

### 3) الجسد الحي

ci.yml الوحيد الحي (نمط §28 المجمد) بصلاحياته الحالية — والاعتماديات ×16 مرشحة مجمدة (سلف 11.1.14 — بلا تثبيت) — و**صفر Cloud Credentials بالPipeline** (لا secrets بالrepo — فحص آلي) — والقفل المجمد نمط Dependency Integrity.

## الاعتماديات

[../engineering/development-environment/testing/automation/ci-security.md](../engineering/development-environment/testing/automation/ci-security.md) — D-111414 سلفاً · [../engineering/development-environment/cicd/deployment-security.md](../engineering/development-environment/cicd/deployment-security.md) — D-111513 · قرار ADR-111718.

## معايير القبول

AC-19 (توثيق CI/CD Security) — العشرة والحرفية والستة بالاتساق.

## المراجع

- [../../.github/workflows/ci.yml](../../.github/workflows/ci.yml) — الحي · [../engineering/development-environment/cicd/adr-register.md](../engineering/development-environment/cicd/adr-register.md) — السجل السلفي · قرار ADR-111718.
