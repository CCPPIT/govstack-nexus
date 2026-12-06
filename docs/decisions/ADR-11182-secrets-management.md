# ADR-11182: إدارة الأسرار (Secrets Management)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11182 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) — **حالة §19 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## السياق (Context)

§9.2 (المتطلبات 1-8: لا أسرار بالDockerfile/Images · لا .env بGit · Secret Management إنتاجياً · تقييد القراءة · عدم الطباعة بالLogs) وSEC-CON-005 (Secret Protection) — والجسد: صفر أسرار بالمستودع (فحص آلي) · .gitignore (.env) · .dockerignore (**/.env — "الأسرار لا تدخل سياق البناء مطلقاً" حرفياً) · production يرفض غياب [مطلوب] — وSecret Leakage **Critical** (§22) — و§23.

## بيان المشكلة (Problem)

أي نموذج إدارة أسرار حاويات يُعتمد؟

## محددات القرار (Decision Drivers)

Secret Leakage Critical · الثمانية الحرفية · الجسد المنفذ (الثلاثية الأولى) · §12.2 (Socket · privileged) · §23.

## البدائل (Options)

1. **Secret Manager خارجي الآن** — مرفوض: بلا بيئة نشر — "البيئات الإنتاجية" حرفياً — بقراره.
2. **أسرار داخل compose/Dockerfile للتسهيل** — مرفوض: يخالف المتطلبين 1-2 حرفياً — Critical.
3. **بلا سياسة** — مرفوض: Critical صريح — السياسة إلزامية.

## القرار المقترح (Proposed Decision)

سياسة **الطبقات-المنفذة**: (1) منع المصدر — .gitignore + .dockerignore (منفذ) · (2) التمرير التشغيلي — env_file حصراً · (3) الإنتاج — Secret Manager بقرار نشر معتمد · (4) التقييد والطباعة — صلاحيات محدودة + حقول السجل الأربعة (BE-013) — وSEC-CON-005 معيار اعتماد أي Image — التفصيل: [CON-009](../engineering/development-environment/containers/security-checklist.md).

## العواقب (Consequences)

إيجابية: Critical معالج بطبقات منفذة مسبقاً. سلبية: بلا Secret Manager محلياً — بقراره.

## المخاطر (Risks)

Secret Leakage (**Critical — §22**) — السياسة الرباعية تعالج.

## الأثر الأمني (Security Impact)

هذا القرار هو المعالجة — "عدم اعتبار Container Isolation بديلاً عن Security Architecture" حرفياً.

## الأثر التشغيلي (Operational Impact)

بلا أسرار قالباً — التعامل موحد عبر env_file.

## الأثر على الاختبار (Testing Impact)

بلا أسرار اختبار — synthetic حصراً.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [CON-009](../engineering/development-environment/containers/security-checklist.md).
