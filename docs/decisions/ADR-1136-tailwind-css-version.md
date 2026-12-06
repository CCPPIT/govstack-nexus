# ADR-1136: إصدار Tailwind CSS (Tailwind CSS Version)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1136 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 |

## السياق (Context)

القائم فعلاً: **Tailwind v4 CSS-first** — @tailwindcss/postcss بpostcss.config.mjs ("بدون config JS — CSS-first") + @import "tailwindcss" + @source لمصادر @nexus/ui + @theme برموز مطابقة لـ@nexus/design-system — و§20: "Tailwind CSS Version — Pending".

## بيان المشكلة (Problem)

أي إصدار Tailwind يُعتمد رسمياً وعلى أي نمط تكوين؟

## محددات القرار (Decision Drivers)

v4 القائمة CSS-first · RTL ثنائي الاتجاه (FE-010) · §24 (لا تعديل configs) · Compatibility Audit عرف المرحلة 11.

## البدائل (Alternatives)

1. **الرجوع إلى v3 بconfig JS** — مرفوض: يكسر القائم ونمط الرموز المركزية.
2. **الترقية إلى أحدث v4.x فوراً** — مرفوض: §24 + مراجعة التوافق.
3. **تثبيت صلب حرفي** — مرفوض جزئياً: أسلوب النطاقات للمستودع — الحسم بالمراجعة.

## القرار المقترح (Proposed Decision)

اعتماد v4 CSS-first **بالتصميم المنفذ** (PostCSS + @theme مركزي من design-system) — الحسم النهائي للإصدار بمراجعة التوافق — التفصيل: [FE-006](../engineering/development-environment/frontend/styling-architecture.md).

## العواقب (Consequences)

إيجابية: نمط رموز مركزي منفذ يمنع "مصدر عشوائي للألوان" (§10.2 حرفياً). سلبية: القرار الرقمي النهائي معلق.

## المخاطر (Risks)

Inconsistent UI (High — §23) — Design System المركزي يعالجها.

## الأثر الأمني (Security Impact)

لا أثر مباشر — الحزم عبر السجل المعلن وfrozen-lockfile.

## الأثر التشغيلي (Operational Impact)

build حي بالقائمة — لا تغيير.

## الأثر على الاختبار (Testing Impact)

7 اختبارات design-system + build حي — التوافق مثبت.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [FE-006](../engineering/development-environment/frontend/styling-architecture.md).
