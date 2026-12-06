# ADR-1395: استراتيجية مراقبة قاعدة البيانات (Monitoring Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1395 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## السياق (Context)

§18 المحاور التسعة والحرفية: **"في مرحلة التطوير، تكفي أدوات التشخيص المناسبة، أما Production Observability فتحتاج تصميماً مستقلاً"** — **والقائم فعلاً**: healthcheck pg_isready (5s/3s/10) + سجلات الحاويات + /api/health/ + سجلات Django الموحدة بمعرف الطلب — وأدوات مراقبة خارجية لا شيء — و§25.

## بيان المشكلة (Problem)

أي استراتيجية مراقبة تُعتمد رسمياً ومتى يتوسع الرصد؟

## محددات القرار (Decision Drivers)

الحرفية الحاكمة (التطوير يكفيه التشخيص) · المحاور التسعة · §25 (لا أدوات) · بيئة النشر معلقة · BE-013 (السجلات الموحدة).

## البدائل (Alternatives)

1. **أدوات مراقبة (Prometheus/مثلها) الآن** — مرفوض: §25 + الحرفية — Production Observability تصميم مستقل.
2. **تجاهل المراقبة نهائياً** — مرفوض: المحاور التسعة تصميم إلزامي.
3. **تشغيل slow query logging بلا قرار** — مرفوض: Database Configuration Changes محظورة.

## القرار المقترح (Proposed Decision)

استراتيجية **التشخيص-أولاً للتطوير**: القائم (healthchecks + السجلات الموحدة) هو "أدوات التشخيص المناسبة" حرفياً — والمحاور المتبقية (أداء · بطء · قياس · أقفال) تُرصد بقرار معتمد مع Production Observability المستقلة (برهان مراحل Operations) — التفصيل: [DBE-016](../engineering/development-environment/database/monitoring-specification.md).

## العواقب (Consequences)

إيجابية: لا حمل رصد بلا حاجة — الجاهزية الحية موثقة. سلبية: بلا رصد كمي الآن — المحاور المتبقية بقراراتها.

## المخاطر (Risks)

Local Environment Drift (Medium) — القناة الموحدة للسجلات تقلل التشتت.

## الأثر الأمني (Security Impact)

السجلات محدودة الحقول (الخمسي الممنوع) — الرصد بلا تسرب.

## الأثر التشغيلي (Operational Impact)

فحصا الجاهزية آليان — توفر القاعدة مقيس فعلاً.

## الأثر على الاختبار (Testing Impact)

test_observability.py حي — المراقبة ضمن الاختبار.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [DBE-016](../engineering/development-environment/database/monitoring-specification.md).
