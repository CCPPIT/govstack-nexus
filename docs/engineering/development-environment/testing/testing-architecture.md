# معمارية الاختبارات — Testing Architecture Document

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية الاختبارات (D-111201 — §3 و§4) |
| **معرف الوثيقة** | MVB-PH11.1.12-D-111201 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.12 — ضمن 11.1 |

## الغرض

توثيق معمارية الاختبارات متعددة المستويات (§3) — بالحرفية الحاكمة: **"لا يلزم تنفيذ كل مستوى في كل تغيير؛ يتم اختيار المستويات بناءً على طبيعة التغيير ومخاطره"** — والهرم (§3.2) — بجرد فعلي للمنظومة الحية.

## النطاق

الطبقات العشر · الهرم · فصل البيئات · الحالة.

## التفاصيل التقنية

### 1) الطبقات العشر (§3.1 — L1..L10) بالجسد الحي

| Layer | Testing Type | Purpose | الجسد |
|---|---|---|---|
| L1 | Unit Testing | اختبار الوحدات الصغيرة | **منفذ حياً** — backend ×3 (22 passed) + frontend vitest ×3 حزم |
| L2 | Component Testing | اختبار المكونات | مرشح — RTL غير مثبت (بقرار) |
| L3 | Integration Testing | اختبار تفاعل الطبقات | مستقبلي — المرحلة 11.1.13 تجهز بيتها |
| L4 | API Testing | اختبار واجهات API | **جزئي حي** — health/live + DRF patterns |
| L5 | Contract Testing | اختبار توافق العقود | عقود api-v1.yaml سلفاً — الأتمتة بقرار |
| L6 | Architecture Testing | التحقق من الحدود المعمارية | **منفذ فعلاً** — test_layer_boundaries + test_module_graph + فاحصان |
| L7 | End-to-End Testing | اختبار رحلات المستخدم | مستقبلي — Playwright بقرار (§14) |
| L8 | Security Testing | التحقق من الضوابط الأمنية | فاحصات الأسرار نمطاً — التوسع بقرار (§11) |
| L9 | Performance Testing | قياس الأداء | مستقبلي — بقرار ADR-111213 (§16) |
| L10 | Acceptance Testing | التحقق من متطلبات الأعمال | مستقبلي — وفق نطاق MVP المعتمد |

### 2) الهرم (§3.2) والتفسير الهندسي

E2E (Few — Critical User Journeys) ← Integration & API (Moderate Coverage) ← Unit & Component (Broad Coverage) — **"Unit Tests: سريعة، معزولة، وتغطي منطق الأعمال"** · **"Integration Tests: تتحقق من التعاون بين المكونات الحقيقية"** · **"E2E Tests: تتحقق من سيناريوهات المستخدم عبر النظام"** — والحرفية: **"يجب أن يكون عدد الاختبارات السريعة والمعزولة أكبر عادةً من اختبارات E2E المكلفة"** — والجسد مطابق: 6 ملفات اختبارات سريعة معزولة حالياً وصفر E2E.

### 3) فصل بيئات الاختبار (§4.1..4.2)

الخماسية (Development · Testing · CI · Staging · Production) بسياسات بياناتها — والعزل السبعة المطلق (Database Instances · Credentials · Storage Buckets · Authentication Secrets · External Service Accounts · Queues · Cache Namespaces — التفصيل: test-isolation-policy) — وبيئة §4.3 المقترحة — والحرفية: **"هذه بنية مستهدفة، وليست دليلاً على إنشاء أي بيئة حالياً"** — والجسد: بيئة Testing الوحيدة المنفذة (DJANGO_SETTINGS_MODULE=config.settings.testing — :memory: + EAGER).

### 4) الحالة الوضعية

**FINAL STATUS: PROPOSED — PENDING APPROVAL (بوابة §29)** · **Implementation: NOT STARTED** · **Tool Installation: NOT AUTHORIZED** · **Infrastructure Changes: NOT AUTHORIZED** · **Tool Selection: PENDING EVALUATION** — و"**No testing infrastructure has been created, installed, executed, or authorized.**" (§29 حرفياً) — والجرد الحي (الاختبارات القائمة) هو Existing Test Inventory (§28 خطوة 2) لا إنشاء بنية.

## الاعتماديات

[testing-strategy.md](testing-strategy.md) — D-111202 · [test-isolation-policy.md](test-isolation-policy.md) — D-111208 · [../quality/test-coverage-governance.md](../quality/test-coverage-governance.md) — CQ-010 السلفي.

## معايير القبول

AC-01 (توثيق Testing Architecture) · AC-02 (تعريف مستويات الاختبار) — العشر بالجسد الحي والحرفيتين.

## المراجع

- [../workflow/testing-workflow-design.md](../workflow/testing-workflow-design.md) — LDW-007 السلفي · [phase-readiness-report.md](phase-readiness-report.md) — D-111217.
