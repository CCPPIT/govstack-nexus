# ADR-111615: المراقبة والملاحظة للبنية (Monitoring and Observability)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111615 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §28) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.16 — ضمن 11.1 |

## السياق (Context)

§17.1 الفئات الخمس و§17.2 المعمارية (Telemetry → Metrics/Logs/Traces → Platform → Alerts) والمرشحون الخمسة (§17.3) — **والحرفية الحاكمة: "يجب اختيار المنظومة وفق Hosting Strategy وحجم النظام والقدرات التشغيلية المتاحة"** — **والجسد الحي**: infrastructure/monitoring/README سلفية و**صفر Monitoring Stack منشور** (§27 حرفياً: "نشر Monitoring Stack" خارج النطاق — compose الحي بلا خدمة مراقبة).

## بيان المشكلة (Problem)

أي منظومة مراقبة تُعتمد؟

## محددات القرار (Decision Drivers)

الحرفية (وفق Hosting Strategy والحجم) · الفئات الخمس (Provisioning Failures · Configuration Drift · Security Events) · المرشحون الخمسة · المرشح السلفي (OpenTelemetry-Compatible — PENDING — لا flip) · §27.

## البدائل (Options)

1. **Prometheus+Grafana فوراً** — مرفوض: §27 ("نشر Monitoring Stack" محظور) — والحرفية ("وفق Hosting Strategy").
2. **Cloud-Native حصراً** — مرفوض: بلا مزود معتمد (ADR-111609) — والارتباط المبكر.
3. **بلا مراقبة** — مرفوض: "Deployment Without Monitoring" خطر سلفي (§27 — D-111515) والمنصة حكومية.

## القرار المقترح (Proposed Decision)

مراقبة **المؤجلة-المقياسة**: الفئات الخمس إطار المتطلبات (Resource Availability · Provisioning Failures · Configuration Drift · Security Events أساس البنية) — والمعمارية السبعية مسار القياس — والاختيار بقرار معتمد بعد Hosting Strategy والحجم الفعلي (المرشح السلفي OpenTelemetry-Compatible نمطاً — لا flip) — والسجلات الحية جسر الانتقال (LDW-008 — لا flip) — والتفصيل: [D-111613](../engineering/infrastructure/infrastructure-monitoring-strategy.md).

## العواقب (Consequences)

إيجابية: لا تضخيم مراقبة مبكر — الاختيار بالحاجة. سلبية: بلا منصة — المراقبة اليدوية والسجلات مؤقتاً.

## المخاطر (Risks)

Poor Cost Visibility (§26) — المراقبة والقياس تعالجان.

## الأثر الأمني (Security Impact)

Security Event Collection بالمجال التاسع — المراقبة عين الأمن.

## الأثر التشغيلي (Operational Impact)

السجلات الحية كما هي — المنصة بقرار.

## الأثر على الاختبار (Testing Impact)

test_observability الحي نمط القياس — الفئات تتوسع بالنشر.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §28). — التفصيل: [D-111613](../engineering/infrastructure/infrastructure-monitoring-strategy.md).
