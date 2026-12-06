# مواصفة البيانات الاصطناعية — Synthetic Data Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | البيانات الاصطناعية (D-111302 — §4) |
| **معرف الوثيقة** | MVB-PH11.1.13-D-111302 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## الغرض

توثيق استراتيجية توليد البيانات الاصطناعية (§4) — والتعريف الحرفي: **"Synthetic Data هي بيانات يتم توليدها اصطناعياً لأغراض التطوير والاختبار دون الحاجة إلى استخدام بيانات أشخاص أو مؤسسات حقيقية"** — بجرد فعلي.

## النطاق

المجالات الاثنا عشر · المتطلبات السبعة · التوليد الحتمي.

## التفاصيل التقنية

### 1) مجالات البيانات المقترحة (§4.2 — الاثنا عشر)

Organizations (Government departments) · Providers (Software companies) · Users (Test accounts) · Building Blocks (Identity, Registry, Payments) · Products · Versions (1.0, 2.0) · Submissions · Assessments · Workflows · Services · Countries · Integrations (Mock provider configurations) — مجالات مقترحة تُموّأ مع كيانات المستودع الفعلية عند الاعتماد.

### 2) متطلبات البيانات المولدة (§4.3 — السبعة)

Validity (مطابقة قواعد البيانات والعقود) · Consistency (لا تناقض بين السجلات المرتبطة) · Uniqueness (منع تعارض المعرفات والفريدة) · Reproducibility (إعادة إنتاج السيناريو) · Diversity (حالات متنوعة) · Privacy (**"عدم تضمين بيانات شخصية حقيقية"**) · Traceability (معرفة مصدر كل مجموعة) — والحرفية الحاكمة: **"دون أن تكشف بيانات حقيقية أو تعتمد على معلومات حساسة"** — متسقة مع سلف §4.2 (منع بيانات المواطنين — D-111208).

### 3) التوليد الحتمي (§4.4) والجسد

**"يفضل دعم Seed ثابت لتوليد نتائج قابلة للتكرار"** — ومثال الفصل تعليمي حصراً (Faker.seed(2027)) بالحرفية: **"هذا المثال تعليمي، ولا يمثل مولداً تم إنشاؤه أو اعتماده للمشروع"** — **والجسد الحي: صفر مولد بيانات** (Faker غير مثبت — فحص آلي — §27: توليد بيانات اختبار فعلية محظور) — والاختبارات الحية قيمها مضمنة يدوياً (Reproducibility منفذة نمطاً بلا مولد).

## الاعتماديات

[test-data-architecture.md](test-data-architecture.md) — D-111301 · [test-data-lifecycle-policy.md](test-data-lifecycle-policy.md) — D-111316 · قرار ADR-111302.

## معايير القبول

AC-03 (تحديد Synthetic Data Strategy) — المجالات والسبعة والحتمية بالحرفية.

## المراجع

- [factory-fixture-architecture.md](factory-fixture-architecture.md) — D-111303 · [phase-readiness-report.md](phase-readiness-report.md) — §27 · قرار ADR-111302.
