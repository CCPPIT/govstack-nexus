# ADR-11113: خط الأساس الأمني للتطوير (Development Security Baseline)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11113 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 |

## السياق (Context)

§14: عشرة مجالات أمنية بمتطلبات حرفية (No Secrets in Git · Least Privilege · Development Isolation · Vulnerability Scanning · Image Security Review · Protected Branches · Secure Workflow Permissions · Sensitive Data Redaction · Environment Separation · Controlled Permissions) — والفعلي: صفر أسرار مدققاً · عزل اختبار كامل · governance/security + SECURITY.md قائمان.

## بيان المشكلة (Problem)

كيف يثبت خط أساس أمني قابل للتحقق دون تثبيت أدوات أمنية جديدة (فحص ثغرات مثلاً) في مرحلة التصميم؟

## محددات القرار (Decision Drivers)

§14 حرفياً · ISA ×25 (سجلات 10.8) · §12 المرحلة 11 (لا أسرار ملتزمة) · §21 (لا تثبيتات) · Simplicity First.

## البدائل (Alternatives)

1. **تثبيت bandit/safety/pip-audit الآن** — مرفوض: §21 — الأداة تسبقها مراجعة توافق وقرار (الفجوة مسجلة بDEV-DEL-012).
2. **تجاهل الفجوتين** — مرفوض: يخالف الشفافية — مسجلتان بخارطة تعزيز معتمدة البوابة.
3. **أسرار بيئة داخل .env.example بقيم حقيقية** — مرفوض: القالب توضيحي حصراً ("لا أسرار حقيقية هنا أبداً" حرفياً).

## القرار المقترح (Proposed Decision)

خط أساس عشري قابل للتحقق: المجالات العشرة بجدول الأدلة الفعلية ([DEA-011](../engineering/development-environment/development-security-baseline.md)) — ما تحقق آلياً يعتمد بأدلته، وما يحتاج أداة يجمد حتى قراره — وأي استثناء أمني يوثق بADR مستقل.

## العواقب (Consequences)

إيجابية: أمن قابل للتدقيق من اليوم الأول بلا أدوات سحابية. سلبية: فجوتان معلقتان بقرارات مستقبلية.

## المخاطر (Risks)

ثقة زائفة بفحوص غائبة — الحالات صريحة بPASS WITH LIMITATIONS لا PASS.

## الأثر الأمني (Security Impact)

هذا القرار هو الأثر — خط أساس موثق قابل للمحقق الآلي.

## الأثر التشغيلي (Operational Impact)

بوابات الجودة الحية (مدققون · ruff · اختبارات) تمنع الانحدار.

## الأثر على الاختبار (Testing Impact)

22 اختباراً حياً + فحص أسرار آلي بالمحقق — أمن مستمر لا نقطة زمنية.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [DEA-011](../engineering/development-environment/development-security-baseline.md).
