# معيار تقارير الاختبارات — Test Reporting Standard

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معيار التقارير (D-111410 — §13) |
| **معرف الوثيقة** | MVB-PH11.1.14-D-111410 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.14 — ضمن 11.1 |

## الغرض

توحيد شكل نتائج الاختبارات (§13) — **"لتسهيل قراءتها وتحليلها ومقارنتها بين التشغيل المحلي وCI"** — بجرد فعلي.

## النطاق

الصيغ الست · البيانات الثلاثية عشر · الحالات السبع · الحرفية الحاكمة.

## التفاصيل التقنية

### 1) صيغ التقارير (§13.2 — الستة)

JUnit XML (Test Results) · LCOV (Coverage) · Cobertura XML (Coverage Integration) · HTML Reports (Human-Readable) · JSON Reports (Machine-Readable) · Playwright HTML Report (Browser Diagnostics) — **والجسد الحي**: النصية (-q) نمط الجسر المعتمد (سلفاً) — والصيغ الست بأدوات القرارات (§26: إنشاء تقارير Coverage فعلية محظور).

### 2) بيانات النتيجة القياسية (§13.3 — الثلاثية عشر)

Test Run ID · Commit SHA · Branch Name · Pull Request ID · Test Suite · Test Case ID · Execution Environment · Start Time · Duration · Result Status · Failure Reason · Error Stack Trace · Related Artifact — **وEngineering Traceability (TA-012 — "ربط النتائج بالتغييرات البرمجية") تتحقق حرفياً بالحقول (Commit SHA · Branch · PR ID)** — والنتائج الحية النصية نمطاً (Evidence — سلفاً §28).

### 3) حالات النتيجة (§13.4 — السبعة) والحرفية الحاكمة

PASSED · FAILED · SKIPPED · BLOCKED ("تعذر تشغيله بسبب اعتماد مفقود") · FLAKY ("نتيجة غير مستقرة") · QUARANTINED ("معزول مؤقتاً وفق سياسة معتمدة") · CANCELLED — **والحرفية الحاكمة: "يجب عدم اعتبار SKIPPED أو QUARANTINED نجاحاً تلقائياً"** — متسقة مع حوكمة Flaky السلفية (D-111214/D-111412 — العزل بقرار موثق لا تخطي) والفشل السلفي ("منع تجاوز الفحص دون موافقة مخولة" — CQ-008).

## الاعتماديات

[test-reporting-specification.md](../test-reporting-specification.md) — D-111213 السلفي · [failure-diagnostics.md](failure-diagnostics.md) — D-111411 · قرار ADR-111411.

## معايير القبول

AC-12 (تحديد Test Reporting Standards) — الستة والثلاثية عشر والسبع بالحرفية.

## المراجع

- [../../../../../scripts/validation/](../../../../../scripts/validation/) — الجسر النصي الحي · [adr-register.md](adr-register.md) — D-111416 · قرار ADR-111411.
