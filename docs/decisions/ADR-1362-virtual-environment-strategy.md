# ADR-1362: استراتيجية البيئة الافتراضية (Virtual Environment Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1362 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Proposed** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## السياق (Context)

§6 حرفياً (الغرض الخماسي · الهيكل · القواعد السبع · التفعيل) — **والقائم منفذ فعلاً**: .gitignore يحوي `.venv/` و`venv/` (القاعدتان 3 و4 — "عدم رفع `.venv` إلى Repository") + setup-dev.ps1 ب`python -m venv .venv` و`.\.venv\Scripts\Activate.ps1` (القاعدتان 5 و6) + بيئة التحقق الحالية خارج المستودع — و§1: venv "Proposed" — و§25: إنشاء Virtual Environment محظور.

## بيان المشكلة (Problem)

كيف تُعتمد استراتيجية العزل رسمياً بلا إنشاء بيئة داخل المستودع الآن؟

## محددات القرار (Decision Drivers)

القواعد السبع حرفياً · الأدلة القائمة · §25 · الحرفية §6.4: "لا يتم تغيير Execution Policy تلقائياً".

## البدائل (Alternatives)

1. **إنشاء .venv داخل المستودع الآن** — مرفوض: §25 حرفياً.
2. **conda/أداة أخرى** — مرفوض: خارج المقترح §1/§6 وvenv يلبي الغرض الخماسي.
3. **بلا عزل** — مرفوض: يخالف القواعد ويعيد Global Package Pollution (Medium — §24).

## القرار المقترح (Proposed Decision)

**venv استراتيجية العزل المعتمدة-المقترحة** كما منفذة فعلاً (gitignore + setup-dev.ps1 + Activate.ps1) — القواعد السبع معيار الالتزام — بيئة كل clone مستقلة حصراً — لا بيئة بالتسليم — التفصيل: [BE-003](../engineering/development-environment/backend/virtual-environment-specification.md).

## العواقب (Consequences)

إيجابية: قرار مؤسس بأدلة قائمة حية. سلبية: التفعيل الآلي الكامل VS Code معلق بقرار تكوين لاحق (لا .vscode الآن).

## المخاطر (Risks)

Global Package Pollution (Medium) — القواعد السبع تعالجه.

## الأثر الأمني (Security Impact)

عزل الحزم يحد من سطح التلوث — "لا Secrets داخل البيئة" (§6.3 بند 7).

## الأثر التشغيلي (Operational Impact)

setup-dev.ps1 واحد ينشئ ويفعل — قابل لإعادة البناء موثقاً.

## الأثر على الاختبار (Testing Impact)

pytest 22 حي ببيئة معزولة — العزل مثبت فعلياً.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [BE-003](../engineering/development-environment/backend/virtual-environment-specification.md).
