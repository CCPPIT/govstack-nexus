# ADR-11216: حوكمة ملفات القفل (Lockfile Governance)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11216 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) — **حالة §22 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## السياق (Context)

§8.2 المتطلبات السبعة (Git · أداة الحزمة · مراجعة · صارم CI · الوسيطة · لا شمولية · التوافق) — والجسد المنفذ: pnpm-lock.yaml بالمستودع (2946 سطراً · '9.0' · معتمد REP-006) + ci.yml "pnpm install --frozen-lockfile" حرفياً + prefer-frozen-lockfile=true + format يستثني "!**/pnpm-lock.yaml" (منع التحرير اليدوي) — و§26: Lockfile Changes: NOT AUTHORIZED.

## بيان المشكلة (Problem)

أي حوكمة قفل تُعتمد لتثبيت الشجرة فعلياً؟

## محددات القرار (Decision Drivers)

المتطلبات السبعة · الجسد المنفذ (4 من 7 فعلياً) · REP-006 · §26 · Version Drift (High).

## البدائل (Options)

1. **تجاهل القفل (npm install حرة)** — مرفوض: يهدم إعادة الإنتاج — Version Drift.
2. **تحرير القفل يدوياً للتسريع** — مرفوض: §8.2 (2) حرفياً — الفساد.
3. **بلا مراجعة للتغييرات** — مرفوض: (3) صريح — سلسلة التوريد مكشوفة.

## القرار المقترح (Proposed Decision)

حوكمة **القفل-المقدس**: القفل داخل Git يحسم الشجرة كاملة — التحديث عبر أداة الحزمة حصراً — أي تغيير مراجعة إلزامية (والتغيير الآن: لا شيء — §26) — التثبيت صارم CI (frozen) — الوسيطة لا تُهمل — ولا تحديثات شمولية غير مبررة — التوافق مع workspace — التفصيل: [DEP-006](../engineering/development-environment/dependencies/lockfile-governance-policy.md).

## العواقب (Consequences)

إيجابية: بيئات متطابقة (Workstations/CI) — الجسد يوفيها فعلاً. سلبية: بلا مرونة مؤقتة — بقراراتها.

## المخاطر (Risks)

Version Drift (High — §25) — Lockfiles تعالج حرفياً.

## الأثر الأمني (Security Impact)

القفل المحسوم يكشف أي حقن حزمة (مقارنة بالمعتمد).

## الأثر التشغيلي (Operational Impact)

2946 سطراً مجمدة — الفاحص يجمدها.

## الأثر على الاختبار (Testing Impact)

CI يفشل على اختلاف قفل — مضمون حالياً.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §27). — التفصيل: [DEP-006](../engineering/development-environment/dependencies/lockfile-governance-policy.md).
