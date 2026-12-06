# ADR-1420: اشتراط Celery (Celery Requirement)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1420 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Conditional** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## السياق (Context)

§6.2 ("Celery هو الخيار المرشح") و§6.5 الحوكمة الثمانية و**"Decision: CONDITIONAL — PENDING APPROVAL"** والحرفية الحاكمة: **"لا يجوز تنفيذ عملية مالية أو حكومية حساسة بطريقة غير مضمونة التكرار دون تصميم واضح للـ Idempotency والـ Transaction Boundaries"** — **والقائم**: خدمة nexus-celery بcompose (`celery -A config worker -l info` — تعليق حرفي) + config/celery.py (autodiscover) + health_tasks.py (ping مرجعي) + EAGER بالاختبار — **بلا مهمة أعمال واحدة** — والسلف: ADR-1376 (11.1.4 — الإعلان-المجمَّد) — و§24: Worker Setup NOT AUTHORIZED.

## بيان المشكلة (Problem)

هل ثبتت حاجة Celery رسمياً وما شروط التسليم التشغيلي؟

## محددات القرار (Decision Drivers)

الحرفية الحاكمة (Idempotency قبل الحساس) · الحوكمة الثمانية · "أمثلة لحالات استخدام محتملة وليست وظائف منفذة" (§6.1 حرفياً) · §24 · الحرفية الحاكمة للمرحلة (الحاجة تسبق).

## البدائل (Alternatives)

1. **إعلان Celery معتمداً كاملاً** — مرفوض: بلا مهمة أعمال — الحوكمة الثمانية بلا قيم معتمدة.
2. **إزالة الخدمة من compose** — مرفوض: §24 + الإعلان معتمد من مراحل سابقة.
3. **إضافة مهمة أعمال للاختبار** — مرفوض: §24 + الحاجة-القائدة حرفياً.

## القرار المقترح (Proposed Decision)

اشتراط Celery **شرطي كما هو**: البنية المعلنة (الخدمة + config + ping) تتجمد بلا استثمار تشغيلي — التسليم التشغيلي الكامل (الحوكمة الثمانية بقيمها: تسمية · إعادة محاولة · مهلات · idempotency · طوابير) بقرار معتمد عند **أول مهمة أعمال فعلية** — والحرفية الحاكمة قيد مطلق لأول عملية حساسة — التفصيل: [LS-004](../engineering/development-environment/local-services/worker-architecture.md).

## العواقب (Consequences)

إيجابية: البنية جاهزة والحوكمة مصممة مسبقاً — لا حمل الآن. سلبية: بلا workers حية للمهام الفعلية — الإعلان غير مستثمر حتى القرار.

## المخاطر (Risks)

Duplicate Task Execution (High — §23) — الحرفية الحاكمة تعالج حرفياً.

## الأثر الأمني (Security Impact)

لا معالجة حساسة بلا ضمان التكرار — القيد المطلق.

## الأثر التشغيلي (Operational Impact)

الحاوية تعمل idle — استهلاك شبه صفر — أمر موحد.

## الأثر على الاختبار (Testing Impact)

EAGER يجري المسار بلا وسيط — Worker Execution محتسبة بالاختبار (LS-017).

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [LS-004](../engineering/development-environment/local-services/worker-architecture.md).
