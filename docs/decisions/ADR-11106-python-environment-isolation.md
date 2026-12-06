# ADR-11106: عزل بيئة Python (Python Environment Isolation)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11106 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 |

## السياق (Context)

§5.1 يضع Virtual Environment ضمن أدوات البايثون، و§3.1 يعلق مدير الحزم (uv / Poetry — Pending Decision) — والقائم: python -m venv + pip install -e ".[dev]" (Makefile install حرفياً) بلا uv.lock/poetry.lock.

## بيان المشكلة (Problem)

كيف تُعزل اعتماديات Python كلياً (عن النظام وعن JavaScript) قبل حسم القرار المعلن للمدير؟

## محددات القرار (Decision Drivers)

Dependency Isolation (§2) · فصل Python عن JS (§7.3 حرفياً) · pyproject مصدر القيود الوحيد · أدوات التطوير الثلاث حصراً.

## البدائل (Alternatives)

1. **تبنّي uv الآن** — مرفوض: قرار §3 معلق — لا اعتماد أداة قبل مراجعتها.
2. **تبنّي Poetry الآن** — مرفوض: نفس السبب + إدخال قفل موازٍ لpnpm-lock بلا حاجة مثبتة.
3. **تثبيت عام بالنظام (بلا venv)** — مرفوض: يهدم العزل ويسمم بيئة النظام.

## القرار المقترح (Proposed Decision)

بيئة افتراضية معزولة لكل مستنسخة: python -m venv → pip install -e ".[dev]" — القيود من pyproject.toml حصراً — فصل كامل عن اعتماديات pnpm — وقرار المدير (uv/Poetry) يبقى معلقاً لبوابته ولا يدخل أي قفل ثانٍ قبل الحسم — التفصيل: [DEA-004](../engineering/development-environment/backend-environment-specification.md).

## العواقب (Consequences)

إيجابية: عزل مثبت الفعلي (22 اختباراً حية بvenv مستقل) · انتقال سلس لأي مدير مستقبلي. سلبية: إعادة إنشاء يدوية للبيئة (توثقها الخطوة 4 بسير العمل).

## المخاطر (Risks)

تثبيت خارج venv بالخطأ — توثيق الأوامر والمحقق يحدان من التسرع.

## الأثر الأمني (Security Impact)

عزل يمنع تسرب اعتماديات النظام للمشروع والعكس — ولا أسرار داخل البيئة.

## الأثر التشغيلي (Operational Impact)

setup-dev.ps1 يوحد إنشاء البيئة والتحقق.

## الأثر على الاختبار (Testing Impact)

pytest-django يعمل بالعزل نفسه محلياً وبCI — تطابق النتائج.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [DEA-004](../engineering/development-environment/backend-environment-specification.md).
