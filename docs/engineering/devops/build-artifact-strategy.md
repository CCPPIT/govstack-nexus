# استراتيجية البناء والمخرجات (Build & Artifact Strategy)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | استراتيجية البناء وإدارة المخرجات |
| **معرف الوثيقة** | MVB-PH11-DEV-016 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11 |

## الغرض

توحيد آلية بناء المكونات — بالمطلوب الثماني §17 وSBOM — **"لا يتم نشر Artifacts إلى مستودعات خارجية قبل اعتماد سياسة النشر والصلاحيات"** (حرفياً).

## النطاق

**المطلوب الثماني حرفياً §17:** Frontend Build · Backend Packaging · Build Reproducibility · Artifact Naming · Versioning · Build Metadata · Artifact Retention Policy · SBOM Assessment.

## التفاصيل التقنية

**الأدلة الفعلية (فحص فعلي):** Frontend Build عبر Turborepo (`pnpm build` — Next "Compiled successfully" + توليد صفحات ثابتة) — Backend Packaging عبر pyproject (metadata كاملة: الاسم والإصدار والقيود) — **قابلية الإعادة**: lockfile مجمد + قيود أرضية-سقف + أوسام مثبتة ([DEV-004](runtime-version-policy.md)) — **الإصدار**: 0.1.0 بسياسة §16 السابقة (إصدار المنتج مقابل حزم @nexus الداخلية — حرفياً CHANGELOG) — التسمية والميتاداتا والاحتفاظ وSBOM **تصميمياً** رهن سياسة النشر المعتمدة (§17 الحرفية — لا نشر خارجي الآن — D-43) — CI يبني تحققياً (`pnpm --filter @nexus/web build`) لا يصدّر.

## الاعتماديات

[DEV-013](cicd-strategy.md) — Release Approval · [ADR-1118](../../decisions/ADR-1118-build-artifact-strategy.md) · D-43.

## معايير القبول

- AC-16: استراتيجية البناء والمخرجات محددة (الثماني + حرفية عدم-النشر).
- الحالة: Proposed — Pending Approval (بوابة §26).

## المراجع

MVB-PH11 §17 · turbo.json · pyproject · D-43.
