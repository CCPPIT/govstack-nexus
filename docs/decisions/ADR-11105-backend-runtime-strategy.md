# ADR-11105: استراتيجية بيئة تشغيل الخلفية (Backend Runtime Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11105 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 |

## السياق (Context)

المكدس المقترح §3.1: Python · Django · DRF — والجرد: pyproject بقيود معلنة Django>=5.1,<5.3 (LTS 5.2 الفعلي 5.2.20) · DRF>=3.15,<3.17 · 45 وحدة بأربع طبقات و84 ملفاً كما هي.

## بيان المشكلة (Problem)

كيف تثبت بيئة الخلفية على أساس مستقر دون تجميد مفرط يمنع الترقية المنطقية؟

## محددات القرار (Decision Drivers)

Django LTS (سلسلة إصدارات 5.2 ممتدة الدعم) · قيود النطاق (>=,<) لا التثبيت الصلب · Dependency Isolation · §21.

## البدائل (Alternatives)

1. **Django 6.x أحدث** — مرفوض: خارج LTS المعلن وخارج القيود القائمة.
2. **FastAPI أو إطار بديل** — مرفوض: يخالف قرار ADR-0004/adr-0003 المعتمدين.
3. **تثبيت صلب (==) لكل حزمة** — مرفوض: يخالف أسلوب النطاقات القائم ويضاعف كلفة الترقية.

## القرار المقترح (Proposed Decision)

Python ≥3.12 + Django 5.2 LTS + DRF بالقيود المعلنة كما هي — بلا تعديل pyproject — والترقيات المستقبلية بمراجعة توافق (DEV-DEL-003) وقرار معتمد — التفصيل: [DEA-004](../engineering/development-environment/backend-environment-specification.md).

## العواقب (Consequences)

إيجابية: قاعدة دعم طويلة (LTS) وسلوك متطابق محلياً وبCI (python 3.12). سلبية: ميزات إصدارات أحدث تبقى مقفلة حتى القرار.

## المخاطر (Risks)

نفاد دعم LTS بعيد الأجل — مسار الترقية موثق بسياسة الإصدارات (DEV-DEL-004).

## الأثر الأمني (Security Impact)

LTS يتلقى ترقيات أمنية — وفحص ثغرات الاعتماديات فجوة CI مسجلة (خارطة مستقبلية).

## الأثر التشغيلي (Operational Impact)

تشغيل موحد: manage.py runserver 0.0.0.0:8000 (backend:dev حرفياً).

## الأثر على الاختبار (Testing Impact)

pytest 22 حية بقيود القائمة — بلا سقف جديد.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [DEA-004](../engineering/development-environment/backend-environment-specification.md).
