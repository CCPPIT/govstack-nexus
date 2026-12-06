# ADR-11134: خط أساس أمن محطة العمل (Workstation Security Baseline)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11134 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 |

## السياق (Context)

§15 المجالات العشرة + الحرفية الحاكمة: **"يجب عدم تعطيل وسائل حماية Windows لتسهيل التطوير دون سبب موثق ومراجعة أمنية"** — وDevice Audit NOT PERFORMED و§23 (Changing Windows Security Settings محظور).

## بيان المشكلة (Problem)

كيف يثبت خط أساس أمني للجهاز دون تعديل إعداداته أو فحصه؟

## محددات القرار (Decision Drivers)

المجالات العشرة حرفياً · Security First وLeast Privilege (§2) · §23 · الحوكمة الأمنية القائمة (governance/security · SECURITY.md · DERS-013).

## البدائل (Alternatives)

1. **تعديل إعدادات Windows للتطوير** — مرفوض: §23 والحرفية معاً.
2. **تعطيل Defender/SmartScreen للتسهيل** — مرفوض: يخالف الحرفية صراحة بلا سبب موثق ومراجعة.
3. **تجاهل خط أساس الجهاز** — مرفوض: 10 مجالات تحكمها §15.

## القرار المقترح (Proposed Decision)

خط أساس عشري **بالتصميم** (المجالات العشرة بروابطها الفعلية) — أي استثناء: سبب موثق + مراجعة أمنية + قرار ADR — والتحقق التشغيلي ضمن Device Audit المستقبلي — التفصيل: [WSA-013](../engineering/development-environment/workstation/workstation-security-baseline.md).

## العواقب (Consequences)

إيجابية: أمن الجهاز جزء الحوكمة الموثقة. سلبية: الحالة الفعلية للجهاز غير متحققة حتى الفحص.

## المخاطر (Risks)

جهاز غير مشفر أو حساب مسؤول-كامل — Device Audit يعالج.

## الأثر الأمني (Security Impact)

هذا القرار هو الخط الأساس ذاته — Encrypted Backups وTrusted Sources وControlled Execution حرفياً.

## الأثر التشغيلي (Operational Impact)

بوابات الجودة القائمة تحمي المستودع — وخط أساس الجهاز يكمل الطبقة.

## الأثر على الاختبار (Testing Impact)

صفر أسرار مدققاً آلياً — مستمر بالمحققين.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [WSA-013](../engineering/development-environment/workstation/workstation-security-baseline.md).
