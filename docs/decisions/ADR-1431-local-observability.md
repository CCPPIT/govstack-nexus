# ADR-1431: الرصد المحلي (Local Observability)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1431 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## السياق (Context)

§16 الحرفية: **"يمكن تأجيل Prometheus وGrafana إلى مرحلة لاحقة إذا لم تكن هناك حاجة فعلية لهما في التطوير المحلي"** — **والقائم**: infrastructure/monitoring/README.md الحرفي ("مراقبة صحة عمال Celery وطول الطوابير ومعدلات الفشل" + **"الخطة: دمج Flower أو مقاييس Prometheus في مرحلة البنية التحتية المتقدمة"**) + healthchecks ×2 + سجلات JSON + /api/health/ + test_observability — و§24: Monitoring Stack فعلي محظور.

## بيان المشكلة (Problem)

متى وكيف تُعتمد أدوات رصد محلية؟

## محددات القرار (Decision Drivers)

الحرفية الحاكمة (التأجيل عند عدم الحاجة) · README المعلن الحرفي (Flower/Prometheus بمرحلة متقدمة) · §24 · معايير LS-019.

## البدائل (Alternatives)

1. **Prometheus + Grafana الآن** — مرفوض: الحرفية صريحة (بلا حاجة فعلية) + §24.
2. **Flower للطوابير الآن** — مرفوض: README يقول "مرحلة البنية التحتية المتقدمة" حرفياً.
3. **بلا توثيق للخطة** — مرفوض: README القائم هو الخطة — يتوثق بقرار.

## القرار المقترح (Proposed Decision)

الرصد المحلي **التشخيص-أولاً**: القائم (healthchecks · سجلات · /api/health/ · logs) هو "أدوات التشخيص المناسبة" — وFlower أو Prometheus/Grafana (README المعلن) يُعتمد بقرار معتمد عند أول حاجة فعلية (قراءة طوابير · تتبع مهام) مع 11.1.7 وما بعدها — التفصيل: [LS-014](../engineering/development-environment/local-services/observability-specification.md).

## العواقب (Consequences)

إيجابية: بلا stack رصد بلا حاجة — المحاور الخمسة المتبقية بقراراتها. سلبية: Queue Status وTask Failures بلا أداة — موثق بالREADME والقرار.

## المخاطر (Risks)

Unnecessary Services (High) — التأجيل الحرفي يعالج.

## الأثر الأمني (Security Impact)

بلا أدوات رصد مكشوفة — Secret-Free Logs قائم.

## الأثر التشغيلي (Operational Impact)

docker logs + /api/health/ مسارا التشخيص — جاهزان.

## الأثر على الاختبار (Testing Impact)

test_observability.py حي — الرصد ضمن الاختبار.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [LS-014](../engineering/development-environment/local-services/observability-specification.md).
