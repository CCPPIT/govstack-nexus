# ADR-11126: حوكمة إضافات VS Code (VS Code Extension Governance)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11126 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 |

## السياق (Context)

§7.2 حرفياً: **"هذه قائمة مرشحة. يجب مراجعة ناشري الإضافات وصلاحياتها وصيانتها قبل اعتمادها"** — الفئات الحادي عشر (Python · Pylance · Django Support · ESLint · Prettier · Tailwind CSS · GitLens · Docker · YAML · EditorConfig · Playwright) و§7.4 القواعد الست.

## بيان المشكلة (Problem)

كيف تُحكم الإضافات (سطح هجوم فعلي) دون تثبيت أي منها الآن؟

## محددات القرار (Decision Drivers)

Trusted Sources (§15 حرفياً) · مراجعة الناشر والصلاحيات والصيانة · لا إضافات مجهولة المصدر (§7.4) · §23.

## البدائل (Alternatives)

1. **تثبيت القائمة كاملة** — مرفوض: §23 + المراجعة المسبقة إلزامية.
2. **لا إضافات أبداً** — مرفوض: يهدم فائدة المحرر الموحد.
3. **تثبيت فردي حر لكل مطور** — مرفوض: يهدم Reproducibility وExtensions Governance.

## القرار المقترح (Proposed Decision)

بوابة حوكمة رباعية لكل إضافة: (ناشر موثوق + صلاحيات مدققة + صيانة حية + حاجة موثقة) ثم توثيق بextensions.json المستقبلي — القائمة الحادية عشر مرشحة-تصميمياً حصراً — والتثبيت بعد Device Audit والموافقة — التفصيل: [WSA-005](../engineering/development-environment/workstation/vscode-configuration-strategy.md).

## العواقب (Consequences)

إيجابية: سطح هجوم مُحكم وبيئة متطابقة بين المطورين. سلبية: تأخر تمكين الأدوات المساعدة حتى البوابة.

## المخاطر (Risks)

إضافة خبيثة أو متروكة — البوابة الرباعية والمراجعة الدورية تعالجان.

## الأثر الأمني (Security Impact)

هذا القرار هو ضابط Trusted Sources (WSA-013) — والقاعدة الأقوى: لا مجهول المصدر حرفياً.

## الأثر التشغيلي (Operational Impact)

قائمة موحدة تقلل فروقات بيئات المطورين.

## الأثر على الاختبار (Testing Impact)

Playwright (مرشح) لن يُعتمد إلا بقرار E2E المعلا — لا أثر اختباري الآن.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [WSA-005](../engineering/development-environment/workstation/vscode-configuration-strategy.md).
