# ADR-11130: عتاد الواجهة الخلفية على المحطة (Backend Toolchain)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11130 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 |

## السياق (Context)

§11 السلسلة الحرفية (Python→venv→**Python Dependency Manager**→Django→DRF→pytest→Backend Validation) والقدرات الثماني — القائم: venv+pip (المدير المتقدم قرار معلق) وType Checking فجوة مسجلة.

## بيان المشكلة (Problem)

كيف تُحكم سلسلة الخلفية وحلقة المدير المعلقة وفقرة Type Checking؟

## محددات القرار (Decision Drivers)

قرار uv/Poetry المعلن (DERS-016) · الأدوات الثلاث حصراً (pyproject) · §23 (Installing Python محظور) · فصل اعتماديات Python عن JS حرفياً.

## البدائل (Alternatives)

1. **اعتماد uv أو Poetry الآن** — مرفوض: قرار معلق ببوابته.
2. **إضافة mypy الآن** — مرفوض: §23 + حوكمة الإضافة الست (DERS-007 §9.3).
3. **تثبيت Python عام بلا venv** — مرفوض: يكسر Isolation Required (§6.1).

## القرار المقترح (Proposed Decision)

سلسلة الخلفية كما في §11 بحلقة المدير المؤقتة (venv+pip) حتى قرار المدير — القدرات الثماني بحالتها (Type Checking فجوة بقرارها) — لا تشغيل Migrations دون مراجعة وموافقة حرفياً — التفصيل: [WSA-009](../engineering/development-environment/workstation/backend-toolchain-specification.md).

## العواقب (Consequences)

إيجابية: سلسلة حية عبر 22 اختباراً وفحوص CI. سلبية: Debugging (launch.json) وType Checking معلقان بقراريهما.

## المخاطر (Risks)

انحراف المفسر عن البيئة المعزولة — توثيق venv إلزامياً يعالج.

## الأثر الأمني (Security Impact)

عزل الاعتماديات يمنع تسرب حزم النظام — ولا أسرار بالإعدادات.

## الأثر التشغيلي (Operational Impact)

backend:dev وbackend:test موحدان — Django checks بCI.

## الأثر على الاختبار (Testing Impact)

pytest+pytest-django حيان — عزل :memory: كامل.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [WSA-009](../engineering/development-environment/workstation/backend-toolchain-specification.md).
