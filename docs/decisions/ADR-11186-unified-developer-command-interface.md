# ADR-11186: واجهة أوامر المطور الموحدة (Unified Developer Command Interface)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11186 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.8 — ضمن 11.1 |

## السياق (Context)

§4.2 الأوامر العشرة المقترحة والحرفية: **"هذه أسماء منطقية مقترحة، وليست أوامر موجودة حالياً"** — والجسد القائم: ROOT-011 (Makefile بأهدافه + dev-commands.ps1 بValidateSet وexit 1) — والمبدأ: "One Project — One Consistent Development Workflow." — و§24: تعديل Repository محظور.

## بيان المشكلة (Problem)

أي واجهة أوامر موحدة تُعتمد وكيف تتوسع فوق الجسد دون استبداله؟

## محددات القرار (Decision Drivers)

الحرفية (مقترحة لا موجودة) · المبدأ الحاكم · ROOT-011 القائم (لا يُهدم) · "أوامر معقدة أو تفاصيل تشغيل داخلية" ممنوعة · §24.

## البدائل (Options)

1. **إنشاء الأوامر العشر الآن** — مرفوض: §24 (تعديل Repository) — التنفيذ بقرار معتمد.
2. **استبدال ROOT-011 بواجهة جديدة** — مرفوض: يهدم الواجهة الموحدة المعتمدة (Makefile + ps1 المتوافق حرفياً).
3. **بلا واجهة موحدة** — مرفوض: المبدأ الأساسي صريح — "عشرات الأوامر" مرفوضة حرفياً.

## القرار المقترح (Proposed Decision)

واجهة **الطبقتين-المتسقتين**: ROOT-011 القائم طبقة التنفيذ (تتجمد §24) — والأوامر العشر (dev:check → dev:clean) طبقة أعلى توحيدية تُنفذ بقرار معتمد (Makefile أهداف + ValidateSet موسع) تشير للأهداف القائمة لا تعيد اختراعها — التفصيل: [LDW-002](../engineering/development-environment/workflow/developer-command-architecture.md).

## العواقب (Consequences)

إيجابية: توسعة بلا هدم — المبدأ محفوظ. سلبية: بلا أوامر موحدة جديدة الآن — موثق بالحرفية.

## المخاطر (Risks)

Complex Developer Workflow (High — §23) — Unified Commands تعالج حرفياً.

## الأثر الأمني (Security Impact)

Input Validation (ValidateSet) وNo Hidden Destructive نمطاً معتمداً.

## الأثر التشغيلي (Operational Impact)

أوامر الجذر الموحدة (Make/PowerShell) تعمل كما هي — لا انقطاع.

## الأثر على الاختبار (Testing Impact)

Makefile test والبوابة القائمة بلا تغيير — 22 passed حي.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [LDW-002](../engineering/development-environment/workflow/developer-command-architecture.md).
