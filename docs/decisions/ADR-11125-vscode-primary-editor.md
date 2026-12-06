# ADR-11125: VS Code محرراً أساسياً (VS Code as Primary Editor)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11125 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 |

## السياق (Context)

§7 حرفياً: "يجب أن يكون VS Code بيئة العمل الرئيسية التي تجمع" المسؤوليات العشر (TS · React · Next · Python · Django · Git · Debugging · Testing · Markdown · Terminal) — و.vscode غائب بالمستودع و"لا تتم كتابة هذه الملفات أو تعديلها في هذه المرحلة" (§7.3).

## بيان المشكلة (Problem)

أي محرر يوحد التجربة عبر TS وPython معاً، وكيف توحَد تهيئته دون ملفات الآن؟

## محددات القرار (Decision Drivers)

طبيعة المكدس المزدوج (TS+Python) · .editorconfig القائم · §23 (Installing VS Code/Extensions محظور) · التهيئة الموحدة القابلة-للمشاركة.

## البدائل (Alternatives)

1. **محرر по-مجال (PyCharm للخلفية + VS Code للواجهة)** — مرفوض: تشتت وتكلفة تراخيص.
2. **WebStorm/أخرى** — مرفوض: بلا دليل تفوق على حاجة مزدوجة-اللغة.
3. **إنشاء .vscode/ الآن** — مرفوض: §7.3 و§23 حرفياً.

## القرار المقترح (Proposed Decision)

VS Code بيئة العمل الرئيسية **بالتصميم** — المسؤوليات العشر وهيج التهيئة (settings/extensions/launch/tasks) موثقة كتصميم — الإنشاء الفعلي بعد Device Audit والموافقة — التفصيل: [WSA-005](../engineering/development-environment/workstation/vscode-configuration-strategy.md).

## العواقب (Consequences)

إيجابية: تجربة موحدة قابلة-للمشاركة لاحقاً (extensions.json). سلبية: بلا تهيئة فعلية الآن — الفحص اليدوي متاح.

## المخاطر (Risks)

تشتت تهيئات فردية قبل التوحيد — التنظيم المستقبلي بالملفات الأربعة يعالجه.

## الأثر الأمني (Security Impact)

"عدم وضع Secrets في Workspace Settings" وWorkspace Trust حرفياً (§7.4).

## الأثر التشغيلي (Operational Impact)

المهام المتكررة (tasks.json المستقبلي) تقترن بالأوامر الموحدة القائمة.

## الأثر على الاختبار (Testing Impact)

تشغيل الاختبارات من المحرر يمر بنفس أوامر package.json — لا مسارات موازية.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [WSA-005](../engineering/development-environment/workstation/vscode-configuration-strategy.md).
