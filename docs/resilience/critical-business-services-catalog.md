# كتالوج الخدمات الحيوية — Critical Business Services Catalog

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | كتالوج الخدمات (D-112003 — §4.2) |
| **معرف الوثيقة** | MVB-PH11.1.20-D-112003 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.20 — ضمن 11.1 |

## الغرض

توثيق الخدمات الحيوية وتصنيفها — والحرفية الحاكمة: **"هذا تصنيف أولي مقترح، ويجب التحقق منه مع أصحاب الأعمال والجهات الحكومية"** — بجرد فعلي.

## النطاق

الخدمات الثمانية · التصنيف · الجسد.

## التفاصيل التقنية

### 1) الخدمات (§4.2 — الثمانية)

| Service | Criticality | Reason |
|---|---|---|
| Identity & Access | Critical | التحكم في الوصول |
| Audit & Governance | Critical | سلامة سجلات الحوكمة |
| Marketplace Catalog | High | الوصول إلى المنتجات المنشورة |
| Provider Submissions | High | استمرارية عمليات المزودين |
| Compliance Assessment | High | استمرارية التقييمات |
| Workflow Engine | High | استمرارية الإجراءات |
| Search | Medium | إمكانية إعادة بناء الفهارس |
| Notifications | Medium | إمكانية تأخير الإشعارات |
| Analytics | Low/Medium | إمكانية تأجيل التحليلات |

### 2) الاتساق والجسد

Critical ×2 متسقة مع أصول نموذج التهديد السلفي (AST-007 User Identity وAST-009 Audit Records — D-111802 — لا flip) — والخدمات التصورية مقابلة بالجرد الحي المحدود (identity_access الوحدة الحية DDD · لا Workflow Engine ولا Search ولا Analytics منفذة فعلياً — السلف المجمد) — **والجسد الحي**: صفر تصنيف معتمد (Gate 1 — §32) — وصفر بوابات منشورة أصلاً (لا نشر — سلف §27).

## الاعتماديات

[business-impact-analysis-specification.md](business-impact-analysis-specification.md) — D-112002 · [../engineering/infrastructure/disaster-recovery-plan.md](../engineering/infrastructure/disaster-recovery-plan.md) — السلف · قرار ADR-112003.

## معايير القبول

AC-02 (تحديد الخدمات الحيوية) — الثمانية بالتصنيف والحرفية.

## المراجع

- [service-dependency-matrix.md](service-dependency-matrix.md) — D-112004 · [../security/iam-architecture.md](../security/iam-architecture.md) — السلف · قرار ADR-112003.
