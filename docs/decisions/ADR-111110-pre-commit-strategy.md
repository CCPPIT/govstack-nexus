# ADR-111110: استراتيجية Pre-commit (Pre-commit Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111110 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) — **حالة §16 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## السياق (Context)

§13.2 المرشحون الثلاثة (pre-commit · Husky · lint-staged) والحرفية: **"اختيار الأدوات يجب أن يراعي الفصل بين بيئة JavaScript/TypeScript وبيئة Python"** وقاعدة "عدم وضع اختبارات طويلة أو فحوصات ثقيلة داخل كل Commit" — والجسد: **pre-commit القائم منفذ فعلاً** بثلاثة مستودعات (pre-commit-hooks ×5 · ruff-pre-commit ×2 · mirrors-prettier) — الخطافات سريعة — وHusky/lint-staged غير مثبتة — و§20: تثبيت Git Hooks محظور.

## بيان المشكلة (Problem)

أي استراتيجية خطافات تُعتمد فوق القائمة؟

## محددات القرار (Decision Drivers)

الحرفية (الفصل بين البيئتين) · قاعدة الخفة · الجسد المنفذ (الموحد) · §20.

## البدائل (Options)

1. **Husky + lint-staged إضافياً** — مرفوض: §20 + تكرار وظيفي (الخطاف الموحد يوفي الفصل: ruff لPython وprettier لJS).
2. **اختبارات كاملة داخل الخطاف** — مرفوض: الحرفية صريحة ("اختبارات طويلة أو فحوصات ثقيلة... إبطاء التطوير") — الاختبارات بالCI.
3. **بلا خطافات** — مرفوض: القائم منفذ فعلاً — إزالته تراجع معتمد.

## القرار المقترح (Proposed Decision)

استراتيجية **الخطاف-الموحد-الخفيف**: pre-commit الأداة الوحيدة (القائمة نمطاً معتمداً — ×3 مستودعات يوفي الفصل الحرفي) — المهام الأربع (Formatting · Linting · Secret Detection مستقبلاً · Basic Static Checks) — ولا اختبارات ثقيلة بالCommit — وإضافة خطاف أسرار (ADR-111108) أو Husky إن اقتضت الحاجة بقرار — التفصيل: [CQ-011](../engineering/development-environment/quality/tool-evaluation-report.md).

## العواقب (Consequences)

إيجابية: الفصل منفذ فعلاً — سرعة Commit محفوظة. سلبية: بلا Secret Detection محلي — بقراره (ADR-111108).

## المخاطر (Risks)

Slow Pipeline شبيه محلياً (§19) — قاعدة الخفة تعالج.

## الأثر الأمني (Security Impact)

حقل Secret Detection مستقبلي — الوبائي placeholders الآن.

## الأثر التشغيلي (Operational Impact)

الخطافات القائمة تعمل — بلا تغيير.

## الأثر على الاختبار (Testing Impact)

الاختبارات الحية بالCI حصراً — الحزم سريعة.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [CQ-011](../engineering/development-environment/quality/tool-evaluation-report.md).
