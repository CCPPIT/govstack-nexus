# مواصفة المراقبة الأمنية — Security Monitoring Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة المراقبة (D-111902 — §5 و§18 و§19) |
| **معرف الوثيقة** | MVB-PH11.1.19-D-111902 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## الغرض

تحديد الأنظمة المطلوب مراقبتها والأحداث المهمة والمنظومة التقنية — بجرد فعلي.

## النطاق

النطاق الرباعي · المنظومة المرشحة · Observability مقابل Security Monitoring.

## التفاصيل التقنية

### 1) النطاق الرباعي (§5)

Application (البوابات الأربعة والBackend والAuthN والWorkflow والUpload وAI عند تنفيذها والتكاملات — والأحداث السبعة من Failed Authentication إلى Unexpected Application Errors) · Infrastructure (النظام التسعي من Compute إلى CI/CD — والأحداث السبعة من Configuration Changes إلى Backup Failures) · Identity (التسعية من Login Success/Failure إلى Unusual Authentication Patterns — اتساق سلفي: المصادِقات والJWT المؤجل — D-111702/111703) · Data Security (الثمانية من Sensitive Data Access إلى Cross-Tenant Access Attempts — اتساق سلفي: Tenant Isolation — D-111721).

### 2) المنظومة المرشحة (§18) والحرفية

Metrics (Prometheus) · Dashboards (Grafana) · Logs (OpenSearch/Elasticsearch) · Collection (Fluent Bit/Vector) · Tracing (OpenTelemetry) · SIEM (Wazuh/Elastic/Splunk/Sentinel) · Alerting (Alertmanager) · Incident (TheHive/Jira) · TI (MISP) · Endpoint (Wazuh Agents/EDR) — **"هذه قائمة مرشحين للتقييم، وليست قرارات اعتماد"** — **"لا ينبغي اعتماد جميع هذه الأدوات دفعة واحدة؛ يجب اختيار الحد الأدنى الذي يحقق متطلبات المراقبة المعتمدة"** — ومعايير الاختيار العشرة (Security · Scalability · Data Sovereignty · Integration · Complexity · Licensing · Cost · Retention · Access Control · Auditability).

### 3) Observability مقابل Security Monitoring (§19) والجسد

"يركز على صحة النظام مقابل المخاطر الأمنية" — Signals الثلاثية (Metrics · Logs · Traces) مقابل الأمنية الستة (Authentication Events · Authorization Events · Audit Events · Threat Indicators · Configuration Changes · Security Findings) — **"يمكن مشاركة بعض مصادر البيانات والأدوات، لكن الأهداف والسياسات والصلاحيات تختلف"** — OpenTelemetry "مرشح لتوحيد جمع بيانات Telemetry، لكنه لا يغني وحده عن SIEM أو منصة إدارة الحوادث" — **والجسد الحي**: صفر منظومة مثبتة (فحص آلي) — والمراقبة السلفية D-111613 (الفئات الخمس والمرشحون الخمسة "بحسب Hosting Strategy") — لا flip.

## الاعتماديات

[security-operations-architecture.md](security-operations-architecture.md) — D-111901 · [../security/infrastructure-security-architecture.md](../security/infrastructure-security-architecture.md) — D-111701 · قرار ADR-111903.

## معايير القبول

AC-02 (تحديد جميع مصادر الأحداث المهمة) — النطاق الرباعي بالأحداث والمنظومة المرشحة.

## المراجع

- [logging-architecture.md](logging-architecture.md) — D-111903 · [../engineering/infrastructure/infrastructure-monitoring-strategy.md](../engineering/infrastructure/infrastructure-monitoring-strategy.md) — السلف · قرار ADR-111903.
