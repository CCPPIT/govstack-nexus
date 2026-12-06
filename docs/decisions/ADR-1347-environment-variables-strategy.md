# ADR-1347: استراتيجية متغيرات البيئة للواجهة (Environment Variables Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1347 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 |

## السياق (Context)

§13 التصنيف الرباعي والقواعد السبع — **والقائم**: NEXT_PUBLIC_API_BASE_URL (بأقواس وفق noPropertyAccessFromIndexSignature) + .env.example الجذري بقاعدتي [مطلوب]/[اختياري] و"لا أسرار حقيقية هنا أبداً" + لا .env فعلي — و§24: Modifying Environment Variables محظور.

## بيان المشكلة (Problem)

كيف تُحكم بيئة الواجهة (NEXT_PUBLIC الحرج) دون تعديل الملفات الآن؟

## محددات القرار (Decision Drivers)

"مراجعة NEXT_PUBLIC_ بعناية" و"عدم إرسال Private إلى Browser" حرفياً · §24 · Secret Exposure **Critical** (§23).

## البدائل (Alternatives)

1. **إنشاء apps/web/.env.example منفصل الآن** — مرفوض: §24 (لا ملفات Configuration) — القالب الجذري الحاكم يكفي.
2. **تفعيل تحقق صارم عند البدء الآن** — مرفوض جزئياً: يتطلب تعديل كود/config — القاعدة 4 تصميم تُبنى بقرار.
3. **NEXT_PUBLIC حر لكل ميزة** — مرفوض: يكسر المراجعة بعناية الحرفية.

## القرار المقترح (Proposed Decision)

التصنيف الرباعي والقواعد السبع **سياسة الواجهة** — NEXT_PUBLIC: مراجعة إلزامية لكل متغير جديد (عام حصراً لا سر) — التحقق عند البدء و.env.local للتطبيق المحلي — يبنى بعد الموافقة دون لمس الملفات القائمة — التفصيل: [FE-011](../engineering/development-environment/frontend/environment-variables-policy.md).

## العواقب (Consequences)

إيجابية: حرفية Critical مغطاة بسياسة موثقة. سلبية: التحقق الآلي عند البدء معلق بقرار التنفيذ.

## المخاطر (Risks)

Secret Exposure (Critical — أعلى أخطار §23) — القواعد السبع والفحص الآلي يعالجان.

## الأثر الأمني (Security Impact)

هذا القرار هو ضابط أعلى الأخطار — Private لا يصل المتصفح أبداً.

## الأثر التشغيلي (Operational Impact)

بيئة واحدة موصوفة بقالب الجذر — لا انزلاق إعدادات.

## الأثر على الاختبار (Testing Impact)

اختبارات vitest بلا اعتماد متغيرات حساسة — عزل.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [FE-011](../engineering/development-environment/frontend/environment-variables-policy.md).
