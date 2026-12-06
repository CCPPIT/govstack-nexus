# ADR-11222: أتمتة تحديث الاعتماديات (Dependency Update Automation)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11222 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) — **حالة §22 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## السياق (Context)

§14: **"يجب ألا تحدث تحديثات المكتبات بصورة عشوائية"** — الفئات السبع والدورة التساعية والقواعد الثمانية — والأدوات المفتاح: Dependabot وRenovate (بالمرشحين §11.2) — والجسد: **صفر أتمتة** (فحص آلي: لا dependabot.yml ولا renovate.json — §26: إعداد Dependabot وRenovate محظور) — والقفل مجمد — وBreaking Updates (High).

## بيان المشكلة (Problem)

أي أتمتة تحديث تُعتمد دون عشوائية؟

## محددات القرار (Decision Drivers)

الحرفية (لا عشوائية) · القواعد الثمانية (Major مستقلة · لا دفعات · Rollback) · ADR-11215 (النطاق-المقفول) · §26.

## البدائل (Options)

1. **Renovate الآن (أوسع)** — مرفوض: §26 حصراً — بقرار بعد البوابة.
2. **Dependabot الآن (أبسط)** — مرفوض: التقييم مقلق — والبوابات الأمنية (ADR-11224) قبله منطقياً.
3. **بلا أتمتة للأبد** — مرفوض: المراجعة الدورية (§14.3 قاعدة 1) تحتاج آلية قابلة للتوسع.

## القرار المقترح (Proposed Decision)

أتمتة **مراجوبة-الحدود**: الأداة (من Dependabot/Renovate بعد تقييم فعلي) تفتح تحديثات فردية لا دفعات — تمر الدورة التساعية كاملة (مراجعة → توافق → قفل → اختبار → أمن وترخيص → كود → دمج) — وMajor مستقلة بArchitecture Review — وSecurity Update Priority Assessment — وRollback مضمونة (git + القفل السابق) — والتفعيل بقرار معتمد — التفصيل: [DEP-012](../engineering/development-environment/dependencies/dependency-update-policy.md).

## العواقب (Consequences)

إيجابية: مسار تحديث منضبط قابل للتوسع. سلبية: بلا أتمتة الآن — يدوية بقرارات (أصلاً لا شيء مسموح — §26).

## المخاطر (Risks)

Breaking Updates (High — §25) — Controlled Updates تعالج.

## الأثر الأمني (Security Impact)

التحديثات الأمنية أولوية لا عشوائية — متسقة مع ADR-11219.

## الأثر التشغيلي (Operational Impact)

لا PRs آلية الآن — التفعيل بقرار مع بوابة الأمن.

## الأثر على الاختبار (Testing Impact)

Run Tests إلزامية بكل تحديث — الحي 22 passed نمط البوابة.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §27). — التفصيل: [DEP-012](../engineering/development-environment/dependencies/dependency-update-policy.md).
