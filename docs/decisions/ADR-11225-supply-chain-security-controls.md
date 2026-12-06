# ADR-11225: ضوابط أمن سلسلة التوريد (Supply Chain Security Controls)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11225 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) — **حالة §22 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## السياق (Context)

§10.2 التهديدات الثمانية (Typosquatting · Dependency Confusion · Malicious Package · Account Compromise · Compromised Release · Vulnerable Dependency · Build Tampering · Registry Risk) و§10.3 الضوابط العشرة — والجسد المنفذ: السجل العام بلا تجاوزات (.npmrc نظيفة) + @nexus/* scoped (Confusion) + القفل المحسوم + pre-commit + توثيق المصادر بالسلاسل — وفجواته: الفحص الآلي وCI Checks وفحص Images (§26) — وSupply Chain Compromise (**Critical**).

## بيان المشكلة (Problem)

أي منظومة ضوابط تُعتمد للتهديدات الثمانية؟

## محددات القرار (Decision Drivers)

الثمانية والضوابط العشرة · Critical الحرفي · الجسد المنفذ (5 من 10) · §26.

## البدائل (Options)

1. **الاعتماد على المراجعة اليدوية فقط** — مرفوض: Critical الحرفي — العين لا تلاحق 2946 سطراً وسيط.
2. **أدوات عديدة فوراً** — مرفوض: §26 + الحرفية §11.2 — التدرج بقرارات.
3. **بلا ضوابط قبل النشر** — مرفوض: Malicious Package Critical — الحزم الحالية قابلة للاختراق عبر وسيطة.

## القرار المقترح (Proposed Decision)

منظومة **الضوابط-العشرة-المتدرجة**: المنفذة (Registries موثوقة · القفل · مراجعة الأسماء · التوثيق · الحسابات معيار مؤسسي) تثبت نمطاً معتمداً — والفجوات (فحص الاعتماديات · CI Security Checks · فحص Images · مراقبة الثغرات) تفعَل بقرارات ADR-11219/11224 وامتداد الحاويات — والتهديدات الثمانية قائمة اختبار كل حزمة جديدة (بند Security بالعشرية) — التفصيل: [DEP-008](../engineering/development-environment/dependencies/supply-chain-security-strategy.md).

## العواقب (Consequences)

إيجابية: خريطة كاملة تهديد↔ضابط بلا فراغ مفتوح. سلبية: بلا أتمتة كاملة — التدرج بقرارات معلقة.

## المخاطر (Risks)

Supply Chain Compromise (**Critical — §25**) — Security Controls تعالج بطبقاتها.

## الأثر الأمني (Security Impact)

هذا القرار الجامع للمرحلة — كل الضوابط تحت مظلته.

## الأثر التشغيلي (Operational Impact)

الضوابط القائمة بلا تغيير — البقية بقرارات.

## الأثر على الاختبار (Testing Impact)

فحص الأسرار بالفاحصات مستمر — نمط المراقبة.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §27). — التفصيل: [DEP-008](../engineering/development-environment/dependencies/supply-chain-security-strategy.md).
