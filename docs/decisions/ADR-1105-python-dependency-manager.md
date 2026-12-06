# ADR-1105 — مدير اعتماديات Python (Python Dependency Manager)

| الحقل | القيمة |
|---|---|
| **المعرف** | ADR-1105 |
| **الوثيقة التفصيلية** | [dependency-management-policy](../engineering/devops/dependency-management-policy.md) |
| **المرحلة** | MVB-PH11 |

## السياق (Context)

§3.1 تعرف "uv or Poetry — Pending Decision" حرفياً — و§7 تطلب Backend مستقلاً بLockfile Strategy وReproducible Installation — والفعلي: pyproject قيوداً وCI يثبت `pip install ".[dev]"` ولا uv.lock/poetry.lock.

## بيان المشكلة (Problem Statement)

أي مدير بايثوني يعتمد — فتتحقق الإعادة-الحتمية دون خلط مع pnpm ولا كسر CI القائم؟

## محددات القرار (Decision Drivers)

"Pending Decision" حرفياً §3.1 · متطلبات §7 الستة · "لا نخلط إدارة حزم Python مع JavaScript" حرفياً §7 · الحالة القائمة (pyproject + pip بالCI عاملة) · §22 ("لا اعتماد أداة قبل مراجعة توافق") وD-43 · ISA-016 (SCA بسلسلة التوريد).

## البدائل (Alternatives)

اعتماد uv الآن (سريع حديث) — خلاف "Pending Decision" وعدم-الاعتماد-قبل-التدقيق حرفياً · اعتماد Poetry — الحذار ذاته · pip الحر — لا lockfile (فجوة §7 معلنة) · **تأجيل القرار بمعاييره المعلنة**.

## القرار المقترح (Proposed Decision)

الخيار الرابع-التصميمي: **القرار معلق بمعاييره المعلنة — المرشحان uv وPoetry يقيَّمان وفق: توافقهما مع pyproject القائم · إعادة-الحتمية (lockfile) · التوافق مع CI القائم · الصيانة والرخصة (معايير §22 السابقة) — "لا نخلط" حرفية قاهرة (مدير بايثوني مستقل حصراً) — الوضع الراهن: pyproject قيوداً و`pip install ".[dev]"` بالCI يحقق التثبيت-المتسق — Lockfile Strategy تنفذ بعد اعتماد المدير (D-43) — لا تثبيت المديرين ولا lockfile الآن (§25)**.

## العواقب (Consequences)

- **إيجابية:** قرار بمعايير لا انحياز؛ CI القائم يظل عاملاً.
- **سلبية:** إعادة-الحتمية البايثونية الكاملة مؤجلة — مقصودة بالحرفية.
- **التفعيل:** بقرار أدوات معتمد (D-43).

## المخاطر (Risks)

- تثبيت محلي ينجح بقيود متجاوزة (كما حدث ببيئة الفحص المؤقتة — DRF 3.18.3 فوق السقف) — يعالج بالتثبيت الرسمي الحرفي (`pip install ".[dev]"`) وDEV-003 توثيقاً.

## الأثر الأمني (Security Impact)

مدير معتمد بمراجعة = نقطة تدقيق سلسلة التوريد (ISA-016) — Dependency Security Review ب§7.

## الأثر التشغيلي (Operational Impact)

تثبيت متسق يختصر مشاكل بيئات الفرق — لا "يعمل عندي" بايثونياً.

## الأثر على الاختبار (Testing Impact)

CI يثبت ويفحص ببيئة حتمية — الاختبارات لا تعتمد على بيئة الفاحص.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26).
