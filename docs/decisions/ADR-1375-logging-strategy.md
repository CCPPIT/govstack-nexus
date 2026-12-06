# ADR-1375: استراتيجية السجلات (Logging Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1375 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## السياق (Context)

§15 — **والقائم أغنى من المقترح**: LOGGING مركزي بbase.py ("منظمة بمعرف الطلب — MVB-PH10.5") بمنسق JSON سطري + RequestIdFilter (ContextVar) + CorrelationIdMiddleware + LOG_LEVEL/LOG_FORMAT من البيئة + /api/health/ + test_observability.py حي — وأدوات التجميع الخارجية غير مثبتة — و§21: Pending.

## بيان المشكلة (Problem)

أي استراتيجية سجلات تُعتمد رسمياً وكيف يتوسع الرصد دون تسرب حساسيات؟

## محددات القرار (Decision Drivers)

المنسق الموحد القائم · الخمسي الممنوع حرفياً · الاحتفاظ والصلاحيات "بمراحل Security وOperations" حرفياً · §25.

## البدائل (Alternatives)

1. **structlog/تجميع خارجي الآن** — مرفوض: §25 + JSON الموحد كافٍ كأساس — الأدوات بقرار عند البنية.
2. **سجلات حرّة لكل وحدة** — مرفوض: يكسر الحقول الأربعة الموحدة والتجميع الآلي.
3. **تسجيل تفصيلي شامل** — مرفوض: يخالف الخمسي الممنوع حرفياً.

## القرار المقترح (Proposed Decision)

اعتماد الاستراتيجية القائمة رسمياً: Python Logging + JSON سطري + Correlation IDs (ContextVar) — الخمسي الممنوع قيداً ملزماً لكل سجل مستقبلي — الرصد المتقدم (تجميع · تتبع أخطاء خارجي) بقراراته بعد مراحل Security/Operations — التفصيل: [BE-013](../engineering/development-environment/backend/logging-specification.md).

## العواقب (Consequences)

إيجابية: أساس رصد حي مؤسس بمعرف الطلب. سلبية: الاحتفاظ والوصول معلقان بمراحلهما (حرفياً) — التجميع بلا أداة.

## المخاطر (Risks)

Insecure Configuration (Critical) — حقول المنسق المحدودة تمنع التسرب البنيوي.

## الأثر الأمني (Security Impact)

الخمسي الممنوع + الحقول الأربعة — سياسة التسرب صفرية بالتصميم.

## الأثر التشغيلي (Operational Impact)

LOG_FORMAT=json جاهز للتجميع — console للتطوير.

## الأثر على الاختبار (Testing Impact)

test_observability.py حي — السجلات ضمن المراقبة الاختبارية.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [BE-013](../engineering/development-environment/backend/logging-specification.md).
