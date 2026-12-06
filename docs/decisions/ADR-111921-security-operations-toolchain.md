# ADR-111921: تأجيل اعتماد منظومة عمليات الأمن (Security Operations Toolchain)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111921 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## السياق (Context)

المرشحون الأحد عشرية (Prometheus · Grafana · OpenSearch · Fluent Bit/Vector · OpenTelemetry · SIEM الخمسة · Alertmanager · TheHive/Jira · MISP · EDR · Cloud Monitoring) — **"هذه قائمة مرشحين للتقييم، وليست قرارات اعتماد"** — **"لا ينبغي اعتماد جميع هذه الأدوات دفعة واحدة؛ يجب اختيار الحد الأدنى الذي يحقق متطلبات المراقبة المعتمدة"** — والجسد: صفر أدوات مثبتة (فحص آلي).

## بيان المشكلة (Problem Statement)

هل تُعتمد المنظومة الآن أم يؤجل الاختيار للحد الأدنى؟

## محددات القرار (Decision Drivers)

الحرفيتان (قائمة مرشحين · الحد الأدنى) · خارج النطاق (نشر Wazuh/Splunk/Sentinel — §30 حرفياً) · لا Cloud معتمد · معايير الاختيار العشرة.

## البدائل (Options Considered)

1. **منظومة كاملة دفعة واحدة** — مرفوض: "لا ينبغي اعتماد جميع هذه الأدوات دفعة واحدة" حرفياً.
2. **نشر Prometheus/Grafana للبداية** — مرفوض: "إنشاء لوحات مراقبة تشغيلية فعلية" خارج النطاق وبيئة اعتماد غير متوفرة.
3. **تأجيل الاعتماد للحد الأدنى المعتمد** — مقبول: القائمة موثقة والاختيار بعد المتطلبات.

## القرار (Decision) والمسوغة (Rationale)

توثيق القائمة المرشحة ومعايير الاختيار العشرة — وتأجيل أي اعتماد بعد تحديد المتطلبات المعتمدة والحد الأدنى (Gate 3) — التفصيل: [../security-operations/security-monitoring-specification.md](../security-operations/security-monitoring-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: لا تضخم أدوات بلا متطلبات — الحد الأدنى مسند. سلبية: بلا منظومة تشغيلية — NOT DEPLOYED.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا تثبيت ولا نشر — الفحص الآلي يثبت الصفر الأدواتي.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-operations/security-monitoring-specification.md](../security-operations/security-monitoring-specification.md).
