# ADR-1379: سير عمل مطور Windows (Windows Developer Workflow)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1379 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Proposed** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## السياق (Context)

§19 التدفق الأربعة عشر + §20 متطلبات Windows/PowerShell التسعة — **والقائم**: scripts/development الثلاثية .ps1 (setup-dev: فحص الأدوات + `python -m venv .venv` + `.\.venv\Scripts\Activate.ps1` · dev-commands: ruff/pytest/format · dev-up) + Makefile help يعرض "الأوامر المتاحة ومكافئات PowerShell" حرفياً + dev-up.ps1 — والحرفيات: **"أوامر الإعداد موثقة ومختبرة في PowerShell، وألا تعتمد على Bash فقط"** و**"أي إعداد أمني أو تغيير في PowerShell يحتاج موافقة منفصلة"** — و§25: لا تعديل Environment Variables ولا Execution Policy ولا ملفات جديدة.

## بيان المشكلة (Problem)

أي سير عمل يُعتمد رسمياً على Windows وكيف يبقى PowerShell-أولاً دون تغييرات نظام؟

## محددات القرار (Decision Drivers)

الثلاثية القائمة · Makefile بمكافئات PowerShell · §20 التسعة · §25 · WSA (11.1.2 — المحطة المعتمدة).

## البدائل (Alternatives)

1. **Bash-first (WSL إلزامياً للخلفية)** — مرفوض: يخالف الحرفية "ألا تعتمد على Bash فقط".
2. **سكربتات جديدة الآن** — مرفوض: §25 (لا ملفات فعلية) — الثلاثية القائمة تكفي.
3. **تغيير Execution Policy تلقائياً** — مرفوض: الحرفية صريحة — موافقة منفصلة.

## القرار المقترح (Proposed Decision)

اعتماد سير العمل القائم رسمياً: التدفق الأربعة عشر بأوامره الحية (§19 — يوثق BE-017) عبر الثلاثية .ps1 ومكافئات PowerShell — PowerShell-أولاً بالتوثيق والاختبار — أي أمر أمني جديد بموافقته المنفصلة — والحسم النهائي للأوامر بعد القرارين ADR-1360/1363 (حرفياً) — التفصيل: [BE-017](../engineering/development-environment/backend/developer-workflow.md).

## العواقب (Consequences)

إيجابية: قرار مؤسس بحي ثلاثي القنوات متوافق Windows. سلبية: الأوامر النهائية معلقة بالقرارين (حرفياً) — VS Code integration بقرار تكوين لاحق.

## المخاطر (Risks)

Windows Command Incompatibility (Medium — §24) — PowerShell Validation (الثلاثية) تعالج.

## الأثر الأمني (Security Impact)

بلا تغييرات نظام تلقائية — كل تغيير بموافقته (الحرفية).

## الأثر التشغيلي (Operational Impact)

setup-dev → activate → install → develop → test — مسار واحد موثق.

## الأثر على الاختبار (Testing Impact)

أوامر الاختبار القائمة (pytest tests/unit -q) متطابقة بين Makefile وps1 وCI.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [BE-017](../engineering/development-environment/backend/developer-workflow.md).
