# مواصفة تكامل معمارية Frontend (Frontend Architecture Integration)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة تكامل معمارية Frontend (FSD × Next.js) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.3-DOC-06 |
| **الخرج المرتبط** | WS-006 — Frontend Architecture Integration |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.3 — هندسة الـ Workspace |

## الغرض

توثيق نمط تكامل Feature-Sliced Design مع Next.js App Router داخل apps/web، بأدوار الطبقات الثمانية، وحل التعارض الجوهري بين طبقة FSD `pages` ومجلد Pages Router القديم — وربط الطبقات بحزم الـ Workspace.

## النطاق

- **يشمل:** تنظيم src/ داخل apps/web وقواعد اتجاه الطبقات والتكامل مع الحزم المشتركة.
- **لا يشمل:** تنفيذ صفحات أو ميزات فعلية (نطاق 10.4).

## التفاصيل التقنية

### 1) طبقات FSD الثمانية وأدوارها (§8)

| الطبقة | المسؤولية | حالة التنفيذ |
|---|---|---|
| app | تهيئة التطبيق والتوجيه (Next.js App Router) | ✅ layout + 5 Route Groups |
| processes | العمليات التجارية المتقاطعة | 📁 باريل فارغ موثق |
| pages | تركيب الصفحات (Page-Level Composition) | ✅ بنمط موثق أدناه |
| widgets | كتل واجهة كبيرة | ✅ 4 ودجت |
| features | إجراءات المستخدم والتفاعلات | 📁 باريل فارغ موثق |
| entities | نماذج واجهة كيانات الأعمال | 📁 باريل فارغ موثق |
| shared | بنية تحتية عامة للواجهة | ✅ إعدادات البوابات |
| styles | التنسيق العام | ✅ globals.css |

### 2) حل تعارض FSD pages × Pages Router (قاعدة §8 الصريحة)

**المشكلة:** Next.js يفحص `src/pages/` كنظام توجيه قديم ويشترط default export لأي ملف برمجي فيه — ما يتعارض مع طبقة FSD بنفس الاسم.

**الحل المعتمد والمنفذ (موثق في system-overview.md):**
1. `pageExtensions: ["tsx","jsx"]` في next.config.mjs → ملفات `.ts` مستبعدة من التوجيه حصراً.
2. باريلات طبقة pages بامتداد `.ts` (لا تُفحص للتوجيه).
3. تركيب JSX للصفحة يعيش في `widgets/` — والاتجاه `pages → widgets` مسموح في FSD.
4. النتيجة: اسم طبقة FSD الرسمي محفوظ دون توليد مسارات زائدة أو تعارض.

### 3) اتجاه استهلاك الحزم داخل الطبقات

| الطبقة | مسموح لها باستيراد |
|---|---|
| app / pages / widgets | @nexus/ui · @nexus/i18n · @nexus/design-system · @nexus/shared-types |
| features / entities | @nexus/shared-types · @nexus/api-client (عبر العقود) |
| shared | @nexus/utilities · @nexus/shared-types · @nexus/api-client |

قاعدة موحدة: الاستيراد عبر الـ Public API حصراً (فحص آلي في validate-workspace-boundaries.py يشمل apps/web).

### 4) البوابات عبر Route Groups

`(public)` · `(government)` · `(provider)` · `(architect)` · `(admin)` — والبوابة السادسة `(governance)` معتمدة تصميمياً وتنفذ في 10.4 (تسوية C-06 في WS-002).

## الاعتماديات

- [applications-workspace.md](applications-workspace.md) (WS-002) · [dependency-boundaries.md](dependency-boundaries.md).
- [../../architecture/system-overview.md](../system-overview.md) — توثيق الحل الأصلي للتعارض.

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| AC-06 | الطبقات الثمانية + حل التعارض الموثق + اتجاه استهلاك الحزم |

## المراجع

1. خطة MVB-PH10.3 (§8).
2. [../../domain-driven-design/bounded-contexts.md](../../domain-driven-design/bounded-contexts.md).
