# مواصفة بيئة Next.js (Next.js Environment Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة بيئة Next.js واستراتيجية العرض |
| **معرف الوثيقة** | MVB-PH11.1.3-FE-004 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

معمارية Next.js (§8): **"Next.js هو إطار العمل المقترح لبناء GOVSTACK NEXUS Web Application"** — مسؤولياته الثمانية ومبادئ App Router الثمانية واستراتيجية العرض الخمسية — والقائم الفعلي يستوفي جوهرها.

## النطاق

التصميم — **بلا إنشاء تطبيق أو تعديل next.config.mjs** (§24 حرفياً: Creating Next.js Application · Creating ملفات Configuration محظورة) — والقائم يوثق كما هو.

## التفاصيل التقنية

### مسؤوليات Next.js (§8.1 حرفياً — ثمان بالأدلة)

Routing (App Router + [locale] قائمة) · Rendering · Application Layouts (layout.tsx بكل بوابة) · Server Components / Client Components (فصل قائم بنمط FSD) · API Integration (api-client قائم) · Static Assets (public/robots.txt) · Build Optimization (turbo build حي).

### App Router — الاستراتيجية المقترحة المنفذة فعلاً (§8.2 حرفياً — المبادئ الثمانية)

| المبدأ الحرفي | الدليل الفعلي |
|---|---|
| تنظيم المسارات حسب الوظائف | app/[locale]/ بحزم البوابات السبع (public · government · provider · architect · admin · governance) |
| استخدام Layouts المشتركة | (public)/layout.tsx + [locale]/layout.tsx قائمة |
| فصل Server Components عن Client Components | نمط FSD القائم (widgets/shared) + reactStrictMode |
| تقليل Client-Side JavaScript عند الإمكان | رؤوس المكونات القائمة Server افتراضياً |
| منع وضع Business Logic المعقد داخل UI Components | @nexus/ui مكونات عرض — المنطق بالحزم والخدمات |
| فصل API Communication عن Presentation | shared/api/api-client.ts قائم منفصل |
| استخدام Error Boundaries وLoading States | error.tsx + not-found.tsx قائمتان ب[locale] |
| **تطبيق Access Control في المكان الصحيح وعدم الاعتماد على إخفاء عناصر الواجهة فقط** | حزم البوابات تعزل المسارات — والتحقق الخلفي مبدأ FE-014 |

### استراتيجية العرض (§8.3 حرفياً — الخمسية بالحالة الفعلية)

| الاستراتيجية | الاستخدام الحرفي المناسب | الحالة الفعلية |
|---|---|---|
| Server Components | صفحات تعتمد على بيانات الخادم | النمط الافتراضي القائم بالمكونات |
| Client Components | التفاعلات التي تتطلب Browser State | مقابلة المكونات التفاعلية عند الحاجة |
| Static Rendering | المحتوى الثابت | build حي — صفحات البوابات placeholders ثابتة |
| Dynamic Rendering | المحتوى المعتمد على بيانات متغيرة | عند أول بيانات خلفية فعلية (لا API Integration منفذة — §24) |
| Streaming | الصفحات التي تستفيد من التحميل التدريجي | مرشحة — بقرار لكل صفحة عند الحاجة |

**"لا يتم اعتماد استراتيجية واحدة لجميع صفحات المنصة"** (حرفياً) — الاختيار لكل نوع صفحة.

### الإعدادات القائمة الفعلية (next.config.mjs — كما هي بلا تعديل)

reactStrictMode: true · **pageExtensions ["tsx","jsx"]** (حصر امتدادات التوجيه — تعايش FSD موثق بسجلات سابقة) · **transpilePackages** للحزم الست المصدرية (@nexus/ui · design-system · utilities · shared-types · i18n · api-client) · **securityHeaders** (nosniff · X-Frame · Referrer · Permissions · CSP Report-Only) — وملاحظة التوافق: الملف فعلياً **next.config.mjs** بينما يرشح §19 next.config.ts — الفرق موثق والتحويل بقرار معتمد فقط.

## الاعتماديات

[ADR-1134 App Router](../../../decisions/ADR-1134-nextjs-app-router.md) · [سجلات الواجهة القديمة](../../../architecture/frontend/fsd-structure.md) · [FE-009 عميل الـAPI](api-client-specification.md).

## معايير القبول

- **AC-04**: Next.js Architecture is Documented — المبادئ الثمانية والاستراتيجية الخمسية والإعدادات القائمة أعلاه.
- next.config.mjs وapps/web كما هما (§24 حرفياً).

## المراجع

1. [مواصفة الواجهة FE-001](frontend-architecture-specification.md).
2. [REP-002 بالسجل المركزي](../../../architecture/repository/repository-decisions.md) — تطبيق واحد متعدد البوابات.
