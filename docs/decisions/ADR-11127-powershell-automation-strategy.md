# ADR-11127: استراتيجية أتمتة PowerShell (PowerShell Automation Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11127 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 |

## السياق (Context)

§8 حرفياً: "PowerShell سيكون واجهة تنفيذ الأوامر الأساسية على Windows" — القائم: سكربتات ×3 بأسماء فعلية (setup-dev · dev-up · dev-commands) يختلف الهيكل المقترح §8.2 (9 ملفات بأسماء أخرى) عنها — **"هذا هيكل مقترح فقط، ولا يعني إنشاء الملفات"**.

## بيان المشكلة (Problem)

كيف توحد الأتمتة دون استبدال سكربتات حية أو إنشاء الملفات المقترحة؟

## محددات القرار (Decision Drivers)

§23 (Running Setup Scripts · Creating Files محظوران) · معايير §8.3 التسعة · Makefile الموازي (ROOT-011) · Automation وMaintainability (§2).

## البدائل (Alternatives)

1. **إنشاء السكربتات التسعة المقترحة** — مرفوض: §8.2 و§23 حرفياً.
2. **استبدال القائمة بأسماء §8.2** — مرفوض: كسر توثيق حي بلا حاجة.
3. **CLI متقاطع-منصات جديد** — مرفوض: أداة جديدة بلا حاجة مثبتة.

## القرار المقترح (Proposed Decision)

PowerShell واجهة الأتمتة الأساسية **بالتصميم** — السكربتات الثلاثة القائمة هي المصادر الحية ومكافئات الحكم للمقترح (setup-dev↔setup · dev-up↔start · dev-commands↔start/status جزئياً) — والمعايير التسع (§8.3) معيار قائمة الالتزام لأي سكربت مستقبلي معتمد — التفصيل: [WSA-006](../engineering/development-environment/workstation/powershell-automation-strategy.md).

## العواقب (Consequences)

إيجابية: استمرارية حية + معيار جودة سكربتي واضح. سلبية: فروق تسمية بين المقترح والقائم — موثقة بجدول المقابلة.

## المخاطر (Risks)

سكربتات مستقبلية تخالف المعايير التسع — بوابة الاعتماد تعالج.

## الأثر الأمني (Security Impact)

No Hardcoded Secrets وNo Destructive Default Actions وControlled Execution (ExecutionPolicy) حرفياً.

## الأثر التشغيلي (Operational Impact)

التكافؤ مع Makefile مراجَع دورياً — لا انحراف واجهتين.

## الأثر على الاختبار (Testing Impact)

أوامر الاختبار عبر dev-commands مطابقة لpackage.json — نتائج متطابقة.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [WSA-006](../engineering/development-environment/workstation/powershell-automation-strategy.md).
