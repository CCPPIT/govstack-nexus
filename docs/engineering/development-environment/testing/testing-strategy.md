# استراتيجية الاختبارات — Testing Strategy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | استراتيجية الاختبارات (D-111202 — §2 و§12 و§28) |
| **معرف الوثيقة** | MVB-PH11.1.12-D-111202 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.12 — ضمن 11.1 |

## الغرض

توثيق الاستراتيجية الرشيدة (Risk-Based) — والمبدأ الأساسي الحاكم: **"Every critical behavior must have an appropriate verification strategy."** — "لا يعني ذلك اختبار كل سطر برمجي بالطريقة نفسها؛ بل اختيار مستوى الاختبار المناسب لكل نوع من المخاطر والسلوكيات" — بحكمة §28 التنفيذية.

## النطاق

المبدأ · النواتج الأربعة عشر · الحوكمة الخماسية عشرة · التغطية.

## التفاصيل التقنية

### 1) المبدأ الأساسي (§2.1)

**"Every critical behavior must have an appropriate verification strategy."** — الاختيار وفق المخاطر لا الشمول الأعمى — متسق مع سلف CQ-010 ("Coverage لا يساوي Quality" والأسبقية Domain/Authorization).

### 2) النواتج المتوقعة (§2.2 — الأربعة عشر) بالحالة

| الناتج | الحالة |
|---|---|
| Testing Architecture واضحة | منفذ — D-111201 |
| فصل بيئات الاختبار عن التطوير والإنتاج | منفذ — testing.py المعزولة (:memory:) |
| اختبار Domain Logic مستقلة | منفذ حياً — test_user_entity |
| اختبار Application Use Cases | منفذ حياً — test_register_user |
| اختبار Database Persistence | **فجوة** — بقرار ADR-111206 (:memory: للوحدات) |
| اختبار REST APIs | جزئي — health/live (التوسع بقرار) |
| اختبار Frontend Components | فجوة — RTL بقرار (الوحدات vitest حية) |
| اختبار User Journeys | فجوة — E2E بقرار |
| اختبار التكاملات بTest Doubles | معيار §9 — بقرار |
| إدارة Test Data وFixtures | سياسة D-111207 — بلا Fixtures فعلية |
| قياس Test Coverage | بقرار ADR-111211 (لا أداة Coverage) |
| دمج الاختبارات في CI | **منفذ فعلاً** — pytest tests/unit + pnpm test |
| تقارير قابلة للمراجعة | تقارير الفاحصات النصية (الجسر) |
| تقليل Flaky Tests | حوكمة D-111214 — صفر flaky حالياً |

### 3) حوكمة التنفيذ (§28 — الخماسية عشرة)

Repository Inspection (منجز) → Existing Test Inventory (منجز — الجرد الحي: backend ×5 + frontend ×3) → Testing Architecture Review (هذه الوثائق) → Tool Compatibility Evaluation (D-111215) → ADR Approval (معلق) → Test Environment Approval → Test Data Policy Approval → Implementation Authorization → Test Infrastructure Setup → Initial Test Implementation → Local Validation → CI Integration → Test Reliability Audit → Documentation → Final Readiness Review — والحرفية الحاكمة: **"يجب تسجيل كل نتيجة فعلية مع Evidence وعدم اعتبار مجرد وجود ملف اختبار دليلاً على نجاح الاختبار"** — Evidence الفعلي: pytest "22 passed" وvitest الحزم (نتائج حية موثقة بالفاحص).

### 4) التغطية (AC-17) وState Machines (§12)

Coverage Measurement Policy: Line vs Branch وBaseline أولاً (سلف CQ-010 + ADR-111211 — لا أداة الآن) — وWorkflow Testing (§12): دورة الرفع الافتراضية (Draft → ... → Withdrawn) وWF-001..008 — والحرفية: **"المخطط يوضح دورة افتراضية مقترحة، ولا يمثل اعتماداً نهائياً لجميع الانتقالات"** — الجسد: بلا workflow module حالياً (identity_access فقط) — اختبارات الانتقالات عند أول وحدة workflow بقرار.

## الاعتماديات

[testing-architecture.md](testing-architecture.md) — D-111201 · [../quality/code-review-policy.md](../quality/code-review-policy.md) — CR-006 سلفاً · قرار ADR-111201/111211.

## معايير القبول

AC-17 (تحديد Coverage Measurement Policy) — Line/Branch وBaseline بالحرفية · AC-12 (تحديد Workflow Testing) — WF-001..008 بالحرفية.

## المراجع

- [../quality/test-coverage-governance.md](../quality/test-coverage-governance.md) — CQ-010 · [phase-readiness-report.md](phase-readiness-report.md) — D-111217.
