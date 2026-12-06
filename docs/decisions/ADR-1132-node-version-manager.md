# ADR-1132: مدير إصدارات Node (Node Version Manager)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1132 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 |

## السياق (Context)

§5.2 حرفياً: خيارات التقييم الأربعة (Direct Installation · nvm-windows · Volta · Corepack) — **"Decision Status: PENDING TECHNICAL REVIEW. لا يتم تثبيت أي مدير إصدارات قبل مراجعة البيئة الحالية"** — والمنصة المستهدفة Windows (WSA).

## بيان المشكلة (Problem)

أي مدير إصدارات يوازن مرونة Windows مع ثبات المشروع؟

## محددات القرار (Decision Drivers)

الخيارات الأربعة حرفياً · Device Audit معلق (WSA-011.2) · §24 (تثبيت المحظور) · تكامل Corepack مع packageManager الحالي.

## البدائل (Alternatives)

1. **Direct Installation لكل المطورين** — مرفوض جزئياً: بلا مرونة تعدد.
2. **nvm-windows إلزامياً الآن** — مرفوض: §24 + المراجعة المعلقة.
3. **Volta إلزامياً الآن** — مرفوض: نفس البوابة — الأرجح توافقاً مع engines عند الحسم.

## القرار المقترح (Proposed Decision)

التقييم الموثق بالأربعة حرفياً — الحسم بعد "مراجعة البيئة الحالية" (Device Audit) — الأرجح مقارنةً: Volta (التثبيت بالمشروع) أو nvm-windows (المرونة) — وCorepack يبقى مسار pnpm المكمل لا بديل Node — التفصيل: [FE-002](../engineering/development-environment/frontend/runtime-specification.md).

## العواقب (Consequences)

إيجابية: خيارات موثقة بمعايير. سلبية: بلا مدير فعلي الآن — engines + setup-dev.ps1 الحلان الحاليان.

## المخاطر (Risks)

تعدد إصدارات فوضوي قبل الحسم — engines يمنع التشغيل المتباين.

## الأثر الأمني (Security Impact)

مدير من مصدر رسمي موثوق — حوكمة المصادر قاهرة.

## الأثر التشغيلي (Operational Impact)

الانتقال بين الإصدارات موحد عند الحسم.

## الأثر على الاختبار (Testing Impact)

لا تغيير — الأوامر موحدة بالسكربتات.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [FE-002](../engineering/development-environment/frontend/runtime-specification.md).
