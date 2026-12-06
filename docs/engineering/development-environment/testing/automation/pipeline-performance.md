# استراتيجية أداء الـPipeline — Pipeline Performance Strategy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | أداء الـPipeline (D-111415 — §18 و§19) |
| **معرف الوثيقة** | MVB-PH11.1.14-D-111415 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.14 — ضمن 11.1 |

## الغرض

توثيق الكاش وإعادة الإنتاج (§18) ومقاييس الأداء (§19) — **والحرفية الحاكمة: "يجب قياس الأداء أولاً، ثم إجراء التحسينات بناءً على البيانات الفعلية"** — بجرد فعلي.

## النطاق

الكاش الخماسي · الإعادة-الإنتاجية · المقاييس الثمانية · التقنيات التسع.

## التفاصيل التقنية

### 1) استراتيجية الكاش (§18.1) وشروطه

pnpm Store Cache · Python Dependency Cache · Test Data Cache عند ملاءمته · Browser Binary Cache عند الحاجة · Build Cache — وشروطه: Cache Key Correctness · Lockfile Hash · Runtime Version · Operating System · Dependency Changes · Cache Invalidation — **والجسد الحي**: cache: pnpm فعلاً بci.yml (سطر مفعّل سلفاً — frozen) — والبقية بقرارات (§26).

### 2) متطلبات إعادة الإنتاج (§18.2) والحرفية الحاكمة

نتائج متقاربة بين: Windows Developer Environment · Linux CI Runner · Local Docker Environment عند استخدامه · Isolated Test Environment — **"يجب توثيق الاختلافات المعروفة، مثل اختلاف نظام الملفات، وحساسية الأحرف، والمسارات، وإصدارات Runtime"** — **والحرفية الحاكمة: "لا تعتمد على نجاح الاختبارات محلياً فقط؛ يجب التحقق من نجاحها في بيئة CI ممثلة للبيئة المستهدفة"** — والجسد الحي: الحي CI فعلاً (ci.yml يمثل Linux Runner بالفحوص ذاتها محلياً — نمط تمثيل معتمد) — والاختلافات التوثيق نمط سلاسل المحطة (Windows workflow سلفاً).

### 3) المقاييس (§19.1 — الثمانية) والتقنيات (§19.2 — التسع)

Pipeline Duration · Queue Time · Test Execution Time · Failure Rate · Flaky Test Rate · Cache Hit Rate · Retry Rate · Mean Time to Feedback — والتقنيات: Parallel Test Execution · Selective Test Execution · Dependency Caching · Test Suite Separation · Efficient Test Fixtures · Minimal Service Startup · Avoid Unnecessary Builds · Reuse CI Artifacts · Reduce Network Dependencies — **والحرفية الحاكمة فوقها: "يجب قياس الأداء أولاً، ثم إجراء التحسينات بناءً على البيانات الفعلية"** — **متسقة حرفياً مع الرباعية المنعّة السلفية ("لا يتم اختراع أرقام أداء" — D-111211/Baseline أولاً — لا flip)** — والقياس الفعلي الوحيد الآن: زمن pytest الحي (0.3s) وزمن البطارية (الفاحص) — نمط Evidence.

## الاعتماديات

[ci-testing-pipeline-specification.md](../ci-testing-pipeline-specification.md) — D-111212 السلفي · [parallelization-strategy.md](parallelization-strategy.md) — D-111413 · قرار ADR-111417/111418.

## معايير القبول

AC-18 (توثيق Cache and Reproducibility Strategy) — الخماسي والشروط والحرفية · AC-19 (تحديد CI Performance Metrics) — الثمانية والتقنيات بالحرفية.

## المراجع

- [../../../../../.github/workflows/ci.yml](../../../../../.github/workflows/ci.yml) — cache: pnpm الحي · [ci-pipeline-architecture.md](ci-pipeline-architecture.md) — D-111408 · قرار ADR-111417/111418.
