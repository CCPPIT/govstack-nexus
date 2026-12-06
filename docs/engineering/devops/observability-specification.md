# مواصفة المراقبة (Observability Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة أساس السجلات والمراقبة |
| **معرف الوثيقة** | MVB-PH11-DEV-015 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11 |

## الغرض

أساسيات المراقبة قبل التوسع — بالسجلات الست والمقاييس الست والارتباط — **"يمكن تقييم OpenTelemetry لاحقاً وفق متطلبات المراقبة الفعلية"** (حرفياً §16).

## النطاق

**Logging الستة حرفياً §16:** Structured Logging · Log Levels · Correlation IDs · Request IDs · Sensitive Data Redaction · Error Context — **Observability الستة حرفياً §16:** Application Health · Service Health · API Latency · Error Rates · Database Connectivity · Resource Utilization.

## التفاصيل التقنية

**الأدلة الفعلية (فحص فعلي):** /api/health (BE-013 حرفياً: "فحص فعلي للاتصال بنتيجة منطقية — بلا أي تفاصيل داخلية حساسة") يغطي Application/Service Health وDatabase Connectivity · إعدادات السجلات بbase.py وISA-017 (Correlation ID · مستويات · "لا كلمات مرور ولا رموز ولا مفاتيح خاصة" حرفياً — التنقيح) · shared/presentation/middleware.py (معالجة الطلبات) — API Latency وError Rates وResource Utilization مقاييس تنتقي أدواتها لاحقاً (§12.1 بBIR-013) — OpenTelemetry **تقييم لاحق حرفياً** (لا تثبيت — D-43) — الاتساق: سلسلة الارتباط [BIR-013](../../architecture/backend-integration/observability-integration-specification.md) (FRONTEND→API→USE CASE→REPOSITORY→DB/ADAPTER→LOGS).

## الاعتماديات

[ISA-017](../../architecture/security-audit/logging-monitoring-security.md) · [BIR-013](../../architecture/backend-integration/observability-integration-specification.md) · [ADR-1117](../../decisions/ADR-1117-observability-foundation.md) · D-43.

## معايير القبول

- AC-15: استراتيجية السجلات محددة (الستة+الستة + حرفية التقييم اللاحق).
- الحالة: Proposed — Pending Approval (بوابة §26).

## المراجع

MVB-PH11 §16 · ISA-017 · BE-013 · D-43.
