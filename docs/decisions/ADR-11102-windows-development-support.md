# ADR-11102: دعم التطوير على Windows (Windows Development Support)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11102 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 |

## السياق (Context)

§5.1 حرفياً: "يتم اعتماد Windows كبيئة عمل مستهدفة وفق سياق التطوير الحالي" — والجرد يثبت التزاماً فعلياً: سكربتات PowerShell ×3 وMakefile ببديل Windows رسمي (ROOT-011).

## بيان المشكلة (Problem)

أي نظام تشغيل تُبنى عليه تجربة المطور الأولى، وكيف تبقى الواجهة موحدة دون غلق الباب على منصات أخرى؟

## محددات القرار (Decision Drivers)

السياق الحالي (Windows) · البنية القائمة PowerShell-first · Portability (§2) · §21 (لا تثبيتات).

## البدائل (Alternatives)

1. **Linux-first** — مرفوض: يخالف السياق الحالي والبنية القائمة (سكربتات .ps1).
2. **WSL2 إلزامي لكل المطورين** — مرفوض: تعقيد إضافي بلا حاجة مثبتة الآن (تقييم لاحق ممكن بقرار).
3. **دعم macOS بالتوازي فوراً** — مرفوض: توسعة بلا مستخدم مثبت — يتحقق لاحقاً عبر ADR-11103.

## القرار المقترح (Proposed Decision)

Windows بيئة عمل مستهدفة وفق السياق الحالي — بواجهة أوامر موحدة ثنائية: Makefile (بملاحظته الحرفية: "GNU Make غير مثبت افتراضياً على Windows؛ البديل الرسمي المتوافق: scripts/development/dev-commands.ps1") وسكربتات setup-dev/dev-up/dev-commands — التفصيل: [DEA-002](../engineering/development-environment/workstation-architecture.md).

## العواقب (Consequences)

إيجابية: تجربة دخول متسقة مع السياق القائم. سلبية: صيانة مسارين للأوامر (Make/PowerShell) — موثقة بإسناد متبادل.

## المخاطر (Risks)

انحراف السكربتين عن التكافؤ — المراجعة الدورية تكتشفه.

## الأثر الأمني (Security Impact)

setup-dev.ps1 يفحص الأدوات وينشئ .env محلياً — بلا أسرار ملتزمة أبداً.

## الأثر التشغيلي (Operational Impact)

دليل الدخول الوحيد: README + السكربتات — بلا خطوات يدوية متعددة.

## الأثر على الاختبار (Testing Impact)

أوامر الاختبار موحدة بpackage.json (backend:test · test) — منصة-محايدة النتائج.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [DEA-002](../engineering/development-environment/workstation-architecture.md).
