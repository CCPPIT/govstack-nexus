# ADR-1348: استراتيجية أمن الواجهة (Frontend Security Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1348 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 |

## السياق (Context)

§17 المتطلبات الأحد عشر والمبدأ الحاكم — **والقائم فعلاً**: securityHeaders بnext.config.mjs (nosniff · X-Frame SAMEORIGIN · Referrer-Policy · Permissions-Policy · **CSP Report-Only** مع الحرفية القائمة "الهدف Strict بـnonce عند النشر") + reactStrictMode + error/not-found boundaries — وFE-013 سجلات الأمن القديمة (frontend-security.md) — و§24: Implementing Authentication محظور.

## بيان المشكلة (Problem)

كيف تُبنى استراتيجية أمن كاملة (مصادقة · CSRF · كوكي) فوق أساس قائم وبلا تنفيذ مصادقة؟

## محددات القرار (Decision Drivers)

المبدأ الحاكم حرفياً (Frontend لا يحل محل Backend) · الرؤوس القائمة · رهانات IAM وD-42 · §24.

## البدائل (Alternatives)

1. **تشديد CSP إلى Strict الآن** — مرفوض: الرصد Report-Only قائم عمداً — الانتقال بقرار بعد قياس الانتهاكات.
2. **تنفيذ مصادقة واجهة الآن** — مرفوض: §24 + رهان IAM المعلن.
3. **الاعتماد على إخفاء UI** — مرفوض: الحرفية §8.2 صريحة بالمنع.

## القرار المقترح (Proposed Decision)

استراتيجية الدفاع-بالطبقات: الرؤوس القائمة (Report-Only→Strict بقرار بعد القياس) + Strict Mode + Boundaries + عزل الحزم + حزم البوابات — **مع المبدأ الحاكم حرفياً**: كل عملية حساسة تتحقق خلفياً — المصادقة/الكوكي/CSRF بقراراتها بعد IAM — التفصيل: [FE-014](../engineering/development-environment/frontend/frontend-security-specification.md).

## العواقب (Consequences)

إيجابية: أساس أمني قائم حي + حرفية الحاكم موثقة. سلبية: المصادقة وCSRF معلقان برهاناتهما.

## المخاطر (Risks)

Secret Exposure (Critical) وXSS — القائمة والقواعد السبع تعالجان.

## الأثر الأمني (Security Impact)

هذا القرار هو الاستراتيجية — التشديد التدريجي الموثق بلا قفزات.

## الأثر التشغيلي (Operational Impact)

قياس انتهاكات CSP يشغَّل في البيئة الحية بلا كسر.

## الأثر على الاختبار (Testing Impact)

سيناريو API Failure States وRole-Based UI بقرار الاختبار — لا اختبار أمني جديد الآن.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [FE-014](../engineering/development-environment/frontend/frontend-security-specification.md).
