# مواصفة مؤشرات الجودة — Quality Metrics Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مؤشرات الجودة (CQ-012 — الخرج D-111112 · §15) |
| **معرف الوثيقة** | MVB-PH11.1.11-CQ-012 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## الغرض

توثيق مؤشرات الجودة (§15) — العشرة — والحرفية: **"لا ينبغي اعتبار هذه المؤشرات أهدافاً رقمية نهائية قبل بناء Baseline واقعي"** — بجرد فعلي للمقيس والمؤجل.

## النطاق

المؤشرات العشرة · الجسد المقيس · البناء.

## التفاصيل التقنية

### 1) المؤشرات العشرة (§15) والجرد الفعلي

| Metric | Purpose | الحالة |
|---|---|---|
| Lint Errors | عدد مخالفات Linting | **مقيس فعلاً** — ruff نظيف (0) بالبطارية |
| Type Errors | أخطاء الأنواع | TS مفروض (tsc) — Python مؤجل بقرار ADR-111106 |
| Test Pass Rate | نسبة نجاح الاختبارات | **مقيس فعلاً** — 22/22 (100%) حي |
| Coverage Trend | اتجاه التغطية | مؤجل — بقرار ADR-111113 (لا أداة Coverage) |
| Security Findings | نتائج الفحص الأمني | مؤجل — بقرار ADR-111107 (لا SAST) |
| Secret Findings | اكتشاف الأسرار | فحص الفاحصات نمطاً (0) — الأداة بقرار ADR-111108 |
| Dependency Vulnerabilities | ثغرات الاعتماديات | سلف DEP-009 (بقرار 11.1.10) |
| Build Success Rate | نجاح البناء | build عبر turbo scripts — CI build بقرار ADR-111111 |
| Complexity Trend | اتجاه التعقيد | مؤجل — بقرار ADR-111109 (لا أداة complexity) |
| PR Quality Gate Pass Rate | معدل اجتياز البوابات | قياسه بعد أعمال PR Template/CODEOWNERS (CQ-009) |

### 2) القاعدة الحاكمة (§15 الختامية)

**"لا ينبغي اعتبار هذه المؤشرات أهدافاً رقمية نهائية قبل بناء Baseline واقعي"** — متسقة مع حرفيتي §9.2 (لا حدود رقمية عشوائية) و§12.2 (النسب بعد القياس) — ثلاثية منع الأهداف الاعتباطية قيد دائم.

### 3) البناء المستهدف

Quality Dashboard أو تقارير CI "يجب إنشاءها" — والجرد: **لا Dashboard بالمستودع** (§20: إنشاء Quality Dashboard محظور — بقرار ADR-111114) — والجسر المؤقت: تقارير الفاحصات النصية (البطارية ×38) نمط قياس فعلي موثق — والDashboard بعد اعتماد المؤشرات والBaseline بقرار.

## الاعتماديات

[complexity-maintainability-policy.md](complexity-maintainability-policy.md) — CQ-007 · [test-coverage-governance.md](test-coverage-governance.md) — CQ-010 · [ci-quality-gates-specification.md](ci-quality-gates-specification.md) — CQ-008 · قرار ADR-111114.

## معايير القبول

AC-15 (تحديد Quality Metrics) — العشرة بالجرد والقاعدة الحاكمة.

## المراجع

- [phase-readiness-report.md](phase-readiness-report.md) — CQ-014 · [../../../../.github/workflows/ci.yml](../../../../.github/workflows/ci.yml) — مصدر المؤشرات الحية · قرار ADR-111114.
