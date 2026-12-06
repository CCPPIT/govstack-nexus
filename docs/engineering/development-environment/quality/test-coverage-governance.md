# حوكمة تغطية الاختبارات — Test Coverage Governance

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | حوكمة التغطية (CQ-010 — الخرج D-111110 · §12) |
| **معرف الوثيقة** | MVB-PH11.1.11-CQ-010 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## الغرض

توثيق دمج الاختبارات مع منظومة الجودة (§12) — **"يجب دمج الاختبارات مع منظومة جودة الكود"** — بالحرفيتين: **"Coverage لا يساوي Quality"** و**"يتم تحديد النسب النهائية بعد قياس المشروع، وليس باختيار نسبة اعتباطية مسبقاً"** — بجرد فعلي.

## النطاق

الفئات الست · الحوكمة السباعية · الجسد والفجوة.

## التفاصيل التقنية

### 1) فئات الاختبار (§12.1 — الستة) بالجسد

| Test Type | Purpose | الجسد |
|---|---|---|
| Unit Tests | اختبار الوحدات منفردة | **منفذ حياً** — tests/unit ×3 (22 passed) |
| Integration Tests | تفاعل المكونات | مستقبلي — المرحلة 11.1.12 تصمم بيتها |
| API Tests | عقود وواجهات API | عقود api-v1.yaml سلفاً + health/live حي |
| Architecture Tests | الحدود المعمارية | **منفذ فعلياً** — test_layer_boundaries + test_module_graph (فئة §12.1 كاملة!) |
| Security Tests | الضوابط الأمنية | فاحصات الأسرار نمطاً — التوسع بقرارات |
| E2E Tests | سيناريوهات المستخدم | Playwright **غير مثبت** (§5.4 سلفاً — بقرار) |

### 2) حوكمة التغطية (§12.2 — السباعية) والحرفيات

**"Coverage لا يساوي Quality"** — والمطلوب: 1. قياس Coverage Baseline. 2. التمييز بين Line Coverage وBranch Coverage. 3. **عدم استهداف رفع الرقم عبر اختبارات بلا قيمة**. 4. تحديد أولويات التغطية وفق Business Risk. 5. إعطاء الأولوية لمنطق Domain وAuthorization وFinancial أو Governance Workflows. 6. وضع Thresholds تدريجية بعد تحليل الوضع الفعلي. 7. منع تخفيض التغطية دون مبرر وموافقة — والحرفية الختامية: **"يتم تحديد النسب النهائية بعد قياس المشروع، وليس باختيار نسبة اعتباطية مسبقاً"** — والجرد الفعلي: **صفر أدوات Coverage مثبتة** (dev trio فقط — بلا coverage.py — §20: فرض Coverage Thresholds وتثبيت الأدوات محظور) — والقياس الأول بقرار ADR-111113.

### 3) الاستراتيجية المستهدفة

الفئات الست إطار بيئة الاختبار (11.1.12 القادمة بنيتها) — والتغطية: Baseline أولاً ثم Thresholds تدريجية بقرار — والأولوية: Domain وAuthorization (الأولوية السلفية DEP-013) — والخطر المقابل: Arbitrary Coverage Thresholds (اختبارات شكلية — §19) — بناء Baseline أولاً يعالج.

## الاعتماديات

[backend-coding-standards.md](backend-coding-standards.md) — CQ-003 · [quality-metrics-specification.md](quality-metrics-specification.md) — CQ-012 (Coverage Trend) · [../backend/testing-specification.md](../backend/testing-specification.md) — BE سلفي · قرار ADR-111113.

## معايير القبول

AC-14 (تحديد Test Coverage Policy) — الستة والسباعية والحرفيتين والفجوة.

## المراجع

- [../../../../apps/backend/tests/](../../../../apps/backend/tests/) — الحزمة الحية · [phase-readiness-report.md](phase-readiness-report.md) — Arbitrary Coverage Thresholds · قرار ADR-111113.
