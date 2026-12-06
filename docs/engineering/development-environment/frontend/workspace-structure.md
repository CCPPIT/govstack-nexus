# هيكل مساحة عمل الواجهة (Workspace Structure)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | هيكل مساحة عمل الواجهة الأمامية ومسؤولياته |
| **معرف الوثيقة** | MVB-PH11.1.3-FE-007 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

معمارية مساحة العمل (§7): الهيكل المستهدف ومسؤوليات الدلائل الثمانية — **"هذا هيكل مستهدف، وليس أمراً بإنشاء كل المجلدات الآن"** (حرفياً) — **"يجب مراجعة ملاءمة Feature-Sliced Design مع حدود Bounded Contexts الخاصة بالمشروع قبل اعتمادها"** (§7.2 حرفياً).

## النطاق

التصميم — **بلا إنشاء أو تعديل مجلدات** (§24 حرفياً) — **والفعلي يطابق الهيكل المستهدف تقريباً بالكامل**: FSD مطبَّق فعلاً (26 ملفاً).

## التفاصيل التقنية

### الهيكل المستهدف مقابل الفعلي (§7.1 — المقابلة)

| المستهدف §7.1 | الفعلي (محقق — 26 ملفاً) | الحكم |
|---|---|---|
| src/app/ | **src/app/[locale]/** بحزم البوابات السبع + error/not-found + middleware خارجها (src/middleware.ts) | قائم — أغنى بـ[locale] والـmiddleware |
| src/features/ | src/features/index.ts (معلن — بلا ميزات منفذة) | قائم هيكلياً |
| src/entities/ | src/entities/index.ts (معلن) | قائم هيكلياً |
| src/widgets/ | **5 widgets فعلياً** (home-page · portal-header · portal-placeholder · portal-card · portal-grid) | قائم |
| src/shared/ | src/shared/config/site-config.ts + shared/api/api-client.ts + index.ts | قائم |
| src/processes/ | src/processes/index.ts (معلن) | قائم هيكلياً |
| src/styles/ | src/styles/globals.css (Tailwind v4 @theme) | قائم |
| src/config/ | **غائب** — config القائمة بshared/config/ | فروق طفيفة موثقة |
| tests/ (بweb) | — (اختبارات vitest بالحزم) | فروق موثقة |
| next.config.ts | **next.config.mjs فعلياً** | فروق موثقة (التحويل بقرار) |
| packages/ (تسع) | التسع قائمة كلها (ui · design-system · shared-types · api-client · api-contracts · i18n · utilities · eslint-config · typescript-config) | قائم مطابق |

### مسؤوليات الدلائل (§7.2 حرفياً — الثمانية)

| الدليل | المسؤولية الحرفية | الدليل الفعلي |
|---|---|---|
| app | Application Routing and Layouts | [locale] بسبع بوابات وlayouts |
| features | Business Features | معلن هيكلياً (بلا ميزات — §24 لا UI) |
| entities | Core Frontend Domain Entities | معلن هيكلياً |
| widgets | Composite UI Components | 5 widgets فعلياً |
| shared | Reusable Infrastructure | site-config + api-client فعليان |
| processes | Cross-Feature Workflows | معلن هيكلياً |
| styles | Global Styling | globals.css قائم |
| config | Frontend Configuration | shared/config/site-config.ts (الفرق الموثق) |

### مراجعة ملاءمة FSD مع Bounded Contexts (§7.2 حرفياً)

المراجعة القائمة: طبقات FSD (features/entities/widgets/processes) تحاكي حدود Bounded Contexts الخلفية (adr-0004) — التطابق البنيوي موثق بسجلات سابقة (docs/architecture/frontend/fsd-structure.md) — والاعتماد النهائي بقرار ADR-1137 — لا إعادة هيكلة هنا (§24).

## الاعتماديات

[ADR-1137 معمارية مجلدات الواجهة](../../../decisions/ADR-1137-frontend-folder-architecture.md) · [fsd-structure القائمة](../../../architecture/frontend/fsd-structure.md) · [REP-002 بالسجل المركزي](../../../architecture/repository/repository-decisions.md).

## معايير القبول

- **AC-07**: Workspace Structure is Reviewed — جدول المقابلة الكامل أعلاه.
- apps/web/src و26 ملفاً كما هي — صفر مجلد جديد (§24 حرفياً).

## المراجع

1. [مواصفة الواجهة FE-001](frontend-architecture-specification.md).
2. [FE-008 الحزم المشتركة](shared-packages-specification.md).
