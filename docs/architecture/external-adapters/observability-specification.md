# مواصفة مراقبة التكاملات (Integration Observability Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة مراقبة التكاملات |
| **معرف الوثيقة** | MVB-PH10.7.12-EA-017 |
| **الإصدار / الحالة** | v1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق الهندسة — GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH10.7.12 |

## الغرض

توثيق **مراقبة التكاملات الخارجية** — المقاييس العشرة وحقول حدث التكامل الثمانية وقائمة المحظورات (§18).

## النطاق

تصميم المراقبة — **بدون كشف بيانات سرية** (حرفياً §18) — لا أجهزة مراقبة جديدة (D-38) — والاتساق: نظام المقاييس الموحد (TX-017 · UOW-017 · QS-018 §18 · DI-020).

## التفاصيل التقنية

### 1) المقاييس العشرة (§18 حرفياً)

Request Count (عدد الطلبات الصادرة) · Success Rate · Failure Rate · Latency (زمن الطلب الخارجي) · Timeout Count · Retry Count · Rate Limit Count (خنق المزود) · **Circuit State** (صحة الاعتمادية — عند تفعيل قاطع مستقبلي EA-010) · Connection Errors (فشل مستوى الشبكة) · Provider Availability (صحة الاعتمادية التشغيلية).

### 2) حقول حدث التكامل الثمانية (§18 حرفياً)

معرف الارتباط (Correlation ID) · معرف المزود · معرف المحول · اسم العملية · النتيجة (Outcome) · المدة · فئة الخطأ · رقم محاولة الإعادة.

### 3) المحظورات الحرفية (§18 — Never log)

**لا تسجل أبداً**: أسرار API · كلمات المرور · المفاتيح الخاصة · رموز الوصول · البيانات الشخصية الحساسة · **الحمولات السرية الكاملة دون حاجة معتمدة واستراتيجية حماية** (حرفياً — اتساق EA-012 متطلب 7 وDI-016/QS-018).

## الاعتماديات

- [../transaction/transaction-observability-specification.md](../transaction/transaction-observability-specification.md) — TX-016/017.
- [../query-services/observability-specification.md](../query-services/observability-specification.md) — QS-018.
- [EA-010](circuit-breaker-assessment.md) · [EA-012](credential-management-specification.md) · [EA-013](error-translation-specification.md).
- [ADR-10712-017](../../decisions/ADR-10712-017-integration-observability.md).

## معايير القبول

- AC-18: متطلبات مراقبة التكاملات موثقة (العشرة + الثمانية + المحظورات الحرفية).

## المراجع

1. مواصفة المرحلة 10.7.12 (§18).
2. [ADR-10712-017](../../decisions/ADR-10712-017-integration-observability.md).
