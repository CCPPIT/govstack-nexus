# تقرير تقييم الأدوات — Tool Evaluation Report

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تقييم الأدوات (D-111215 — §13 و§22) |
| **معرف الوثيقة** | MVB-PH11.1.12-D-111215 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.12 — ضمن 11.1 |

## الغرض

توثيق تقييم أدوات الاختبار (§22) — المصفوفة السبعة عشر والمعايير العشرة — والحرفية: **"يجب ألا نضيف أداة لمجرد أنها مشهورة؛ بل يجب أن يكون لها دور محدد في منظومة الاختبار"** — بجرد فعلي للمثبت والمرشح.

## النطاق

المصفوفة · المعايير العشرة · Property/Mutation · الجرد · التوافق.

## التفاصيل التقنية

### 1) المصفوفة (§22 — بالحالات الحرفية والجرد الفعلي)

| Tool | Purpose | Status | الجرد |
|---|---|---|---|
| Vitest | Frontend Unit Tests | Proposed | **مثبت فعلاً** (root devDep + test scripts) |
| React Testing Library | Component Tests | Proposed | غير مثبت |
| Playwright | E2E Tests | Proposed | غير مثبت |
| MSW | API Mocking | Proposed | غير مثبت |
| pytest | Python Testing | Proposed | **مثبت فعلاً** (dev trio) |
| pytest-django | Django Integration | Proposed | **مثبت فعلاً** |
| Factory Boy | Test Factories | Proposed | غير مثبت |
| Faker | Synthetic Data | Proposed | غير مثبت |
| Coverage.py | Python Coverage | Proposed | غير مثبت |
| Hypothesis | Property-Based Tests | Proposed | غير مثبت |
| Schemathesis | API Schema Testing | Proposed | غير مثبت |
| Pact | Contract Testing | **Optional** | غير مثبت |
| Testcontainers | Integration Infrastructure | Proposed | غير مثبت |
| k6 | Performance Testing | **Optional** | غير مثبت |
| Locust | Python Load Testing | **Optional** | غير مثبت |
| axe-core | Accessibility Testing | Proposed | غير مثبت |
| mutmut | Mutation Testing | **Optional** | غير مثبت |

— **مثبت ×4 · غير مثبت ×13** (فحص آلي — §27: تثبيت أدوات الاختبار محظور) — والاعتماد أداة-أداة بقراراتها (Proposed ≠ مثبت — الحرفية الأم).

### 2) معايير الاختيار (§22.1 — العشرة)

Compatibility · Maintenance Status · License · Security · Developer Experience · CI Compatibility · Runtime Performance · Documentation Quality · Community Support · Integration Complexity — والحرفية الحاكمة: **"يجب ألا نضيف أداة لمجرد أنها مشهورة؛ بل يجب أن يكون لها دور محدد في منظومة الاختبار"** — متسقة مع سلف CQ-011 ("عدم تشغيل أدوات متعددة تؤدي الوظيفة نفسها دون مبرر").

### 3) Property-Based وMutation (§13 — بالحرفية)

Hypothesis: اختبار الخصائص العامة عبر مدخلات متعددة (Validation · Date/Time · Identifier Parsing · Serialization · State Invariants) — "الهدف هو اكتشاف الحالات غير المعتادة" — وmutmut للMutation — والحرفية: **"يجب تقييم تكلفة التشغيل وملاءمة النطاق قبل إضافته إلى CI؛ ويمكن استخدامه دورياً على الوحدات الأكثر حساسية بدلاً من كل تغيير"** (Optional — بالmatrix).

### 4) التوافق (AC-20) والجسد الحي

Compatibility Audit فعلي: pytest + pytest-django (:memory: + EAGER) وVitest (الحزم الثلاث عبر turbo) تعمل معاً بلا تعارض — **نتائج حية موثقة**: pytest "22 passed" + vitest 3 ملفات (utilities WS-009 · tokens · i18n) عبر "pnpm test" — والفاحص يسلسل كلتيهما — والتوسع بأدوات القرارات.

## الاعتماديات

[backend-testing-specification.md](backend-testing-specification.md) — D-111204 · [../quality/tool-evaluation-report.md](../quality/tool-evaluation-report.md) — CQ-011 السلفي · قرارات ADR-111202..111215.

## معايير القبول

AC-20 (تقييم توافق الأدوات المقترحة) — المصفوفة والجرد والتوافق الحي.

## المراجع

- [../../../../apps/backend/pyproject.toml](../../../../apps/backend/pyproject.toml) — المثبت الحي · [../../../../packages/utilities/tests/utilities.test.ts](../../../../packages/utilities/tests/utilities.test.ts) — vitest الحي · قرارات ADR-111202..111215.
