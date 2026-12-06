# مواصفة بيئة اختبار الواجهة (Testing Environment Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة بيئة اختبار الواجهة الأمامية |
| **معرف الوثيقة** | MVB-PH11.1.3-FE-013 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

معمارية الاختبار (§15): الطبقات الست والأدوات المرشحة الأربع — **"يجب تحديد الأدوات النهائية بعد مراجعة التوافق مع Next.js وإعدادات المشروع"** (حرفياً) — والحرفية الحاكمة: **"هذه سيناريوهات اختبار مستهدفة، وليست دليلاً على وجود هذه الوظائف حالياً"** (§15.3).

## النطاق

التصميم — **بلا اختبارات أو أطر جديدة** (§24 حرفياً) — والقائم: vitest حي (22 اختباراً بالحزم).

## التفاصيل التقنية

### طبقات الاختبار (§15.1 حرفياً — الست بالحالة الفعلية)

| الطبقة | الغرض الحرفي | الحالة الفعلية |
|---|---|---|
| Unit Testing | Test Individual Units | ✓ حي — vitest بالحزم (utilities 6 · i18n 9) |
| Component Testing | Test UI Components | ✓ حي — design-system (7) — React Testing Library **مرشحة غير مثبتة** |
| Integration Testing | Test Component Interactions | مرشح — بوابة vitest القائمة تسمح به مستقبلاً |
| End-to-End Testing | Test User Journeys | tests/e2e معلن هيكلياً — **Playwright مرشح** (ADR-1345 — فجوة مسجلة) |
| Accessibility Testing | Validate Accessibility | مرشح — أدوات ADR-1350 غير مثبتة |
| Visual Regression | Detect UI Changes | مرشح — بقرار الاختبار المعتمد |

### الأدوات المرشحة (§15.2 حرفياً — الأربع)

| الأداة | الحالة |
|---|---|
| Vitest | ✓ قائمة فعلاً (22 اختباراً حية عبر turbo) |
| React Testing Library | مرشحة غير مثبتة (تصعد مع قرار Component Testing) |
| Playwright | مرشحة — قرار E2E معلق (عرف DERS-004/FE-017) |
| Accessibility Testing Tools | مرشحة — ADR-1350 |

**"يجب تحديد الأدوات النهائية بعد مراجعة التوافق مع Next.js وإعدادات المشروع"** — لا تثبيت الآن (§24).

### السيناريوهات الحرجة المستهدفة (§15.3 حرفياً — الأحد عشر)

Login and Logout · Role-Based UI · Organization Management · Marketplace Discovery · Building Block Catalog · Service Design Workflow · Provider Submission · Compliance Review · **Arabic RTL** · **English LTR** · API Failure States — **"هذه سيناريوهات اختبار مستهدفة، وليست دليلاً على وجود هذه الوظائف حالياً"** (حرفياً) — وواجهات المنصة الفعلية placeholders بحزم البوابات (لا Authentication ولا Marketplace منفذة — §24) — والسيناريوهات خريطة مستقبلية بقراراتها.

## الاعتماديات

[ADR-1345 إطار الاختبار](../../../decisions/ADR-1345-testing-framework.md) · [DERS-011 متطلبات الاختبار](../requirements/testing-requirements.md) (TR-006/007) · [FE-012 بوابات الجودة](code-quality-specification.md).

## معايير القبول

- **AC-13**: Testing Strategy is Defined — الطبقات الست والأدوات والسيناريوهات بحرفيتها أعلاه.
- vitest واختبارات الحزم كما هي — صفر اختبار أو إطار جديد (§24 حرفياً).

## المراجع

1. [مواصفة الواجهة FE-001](frontend-architecture-specification.md).
2. [FE-010 RTL](internationalization-specification.md) (السيناريوهان التاسع والعاشر).
