# ADR-11189: استراتيجية التحقق من الجاهزية (Readiness Validation Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11189 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.8 — ضمن 11.1 |

## السياق (Context)

§9 المفاهيم الثلاثة (Liveness · Readiness · Dependency Health) والمصفوفة الثمانية وتقرير الحالة — والجسد: healthchecks ×2 (نمط المعايير) + /api/health/ + الفجوات الثلاث الموثقة (CON-010 — 11.1.7) — والنموذج الخماسي للنتائج (§6.2) — و§24.

## بيان المشكلة (Problem)

أي استراتيجية تحقق جاهزية تُعتمد وكيف تُصدر حالة موحدة؟

## محددات القرار (Decision Drivers)

التمايز الثلاثي الحرفي · "depends_on وحده لا يكفي" (سلفاً) · "فشل اختيارية ≠ فشل البيئة" · الخماسي (PASS/WARNING/FAILED/NOT APPLICABLE/NOT CHECKED) · §24.

## البدائل (Options)

1. **status.ps1/doctor.ps1 الآن** — مرفوض: §24 — بقرار ADR-11190/التنفيذ.
2. **اعتبار العملية شغالة = جاهزة** — مرفوض: يخالف المفاهيم الثلاثة حرفياً.
3. **فحص جميع الخدمات إلزامياً** — مرفوض: يخالف NOT REQUIRED (الملف الحاكم).

## القرار المقترح (Proposed Decision)

استراتيجية **الجاهزية-المقيسة**: كل خدمة تحقق من مصفوفتها (HTTP · Health · Connection · Ping · Worker · Storage · Availability) — والحالة من الخماسي المشتق بالملف (Minimal → الاختياريات NOT REQUIRED) — والتقرير الموحد (READY/STOPPED/NOT REQUIRED + Overall) بقرار — والفجوات الثلاث تُغلق بقرار CON-010 الموازي — التفصيل: [LDW-006](../engineering/development-environment/workflow/service-readiness-specification.md).

## العواقب (Consequences)

إيجابية: تقرير حالة موحد قابل للتوليد الآلي لاحقاً. سلبية: بلا أداة إصدار الآن — الجسد (healthchecks) يغطي الثنائية.

## المخاطر (Risks)

Startup Race Conditions (High) — Readiness Validation المعالج الحرفي.

## الأثر الأمني (Security Impact)

فحوص داخلية لا تكشف معلومات — خماسية النتائج بلا قيم سرية.

## الأثر التشغيلي (Operational Impact)

docker compose ps + healthchecks مسارا التحقق الحاليان.

## الأثر على الاختبار (Testing Impact)

test_observability (4) حي — نمط التحقق التطبيقي.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [LDW-006](../engineering/development-environment/workflow/service-readiness-specification.md).
