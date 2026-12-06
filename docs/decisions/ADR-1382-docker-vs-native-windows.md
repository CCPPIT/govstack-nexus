# ADR-1382: Docker مقابل Native Windows (Docker vs Native Windows)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1382 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## السياق (Context)

§6.1/§6.2 المقارنة الحرفية بين الخيارين + §6.3 (WSL2) — والقائم: compose كامل للخيار Docker (REP-009 معتمد بالمرحلة 11) + وضع Docker Desktop بقرار المحطة (WSA-011.12 — Docker Desktop Adoption) — وDevice Audit معلق (WSA-011.2) — و§25: "إنشاء Docker Compose فعلي" محظور (والقائم يوثق كما هو).

## بيان المشكلة (Problem)

متى يبرر الانتقال بين Docker وNative، وكيف يُحسم التعارض إن وُجد على جهاز المطور؟

## محددات القرار (Decision Drivers)

المقارنة الحرفية (simplicity مقابل reproducibility) · "استراتيجية أساسية واحدة" · وضع Docker Desktop المعلن · CI Compatibility (docker جاهز للخط المستقبلي).

## البدائل (Alternatives)

1. **Native بديلاً رئيسياً الآن** — مرفوض: تخلٍ عن الجسد الحي بلا حاجة مثبتة.
2. **الجمع (Native + Docker معاً)** — مرفوض: النسخ المتعددة الحرفية — تعارض منافذ.
3. **إلغاء Docker نهائياً** — مرفوض: يهدم REP-009 المعتمد وCI المستقبلي.

## القرار المقترح (Proposed Decision)

**Docker المسار الأساسي الوحيد** (محاذاة ADR-1381) — Native مسار استثناء موثق فقط عند فشل بيئة Docker بشكل دائم وبقرار معتمد — وحسم التعارض: لا قاعدة ثانية على نفس الجهاز أبداً — التفصيل: [DBE-003](../engineering/development-environment/database/hosting-strategy.md).

## العواقب (Consequences)

إيجابية: قرار واحد متسق مع المرحلة 11 والمحطة. سلبية: اعتماد Docker Desktop — تحديات موارد المعلنة.

## المخاطر (Risks)

Multiple PostgreSQL Installations (Medium) — المسار الواحد يعالج.

## الأثر الأمني (Security Impact)

سطح أقل (لا خدمة Windows قاعدة) — إدارة مركزية.

## الأثر التشغيلي (Operational Impact)

docker-up/down متطابقة للجميع — Local Environment Drift (Medium) يخفض.

## الأثر على الاختبار (Testing Impact)

:memory: يعزل الاختبار كلياً — لا أثر.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [DBE-003](../engineering/development-environment/database/hosting-strategy.md).
