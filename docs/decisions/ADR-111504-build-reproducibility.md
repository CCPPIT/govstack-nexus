# ADR-111504: قابلية إعادة إنتاج البناء (Build Reproducibility)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111504 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §24 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## السياق (Context)

§6.3 السبعة (Lockfile Integrity · Controlled Runtime Versions · Stable Dependencies · Consistent Configuration · Controlled Environment · Documented Inputs · Build Provenance) والحرفية الحاكمة: **"يجب عدم افتراض أن جميع Builds ستكون متطابقة على مستوى Binary Hash دون تحديد ما إذا كانت الأدوات تدعم Reproducible Builds فعلياً"** — **والجسد الحي**: القفل المجمد (pnpm-lock — REP-006) + الإصدارات المضبوطة (node:20 · python:3.12-slim · packageManager pnpm@9.15.9) منفذة فعلاً.

## بيان المشكلة (Problem)

أي سياسة إعادة إنتاج تُعتمد بلا افتراض Hash؟

## محددات القرار (Decision Drivers)

الحرفية (لا افتراض Binary Hash) · السبعة · الجسد (القفل والإصدارات فعلاً) · سلف Frozen (DEP-006).

## البدائل (Options)

1. **ادعاء Bit-by-bit Reproducible** — مرفوض: الحرفية صريحة ("دون تحديد ما إذا كانت الأدوات تدعم").
2. **بلا قفل** — مرفوض: القفل المجمد حي فعلاً (سلف REP-006) — والتراجع.
3. **بلا ضبط إصدارات** — مرفوض: Controlled Runtime Versions مطلب — والبنية مضبوطة فعلاً.

## القرار المقترح (Proposed Decision)

سياسة **إعادة-الإنتاج-المسندة**: السبعة متطلبات كل Build — والمسند فعلاً (القفل المجمد + الإصدارات المضبوطة node:20/python:3.12-slim/pnpm@9.15.9) — والتحقق من دعم الأدوات لReproducible Builds قبل أي ادعاء تطابق ثنائي (الحرفية) — وBuild Provenance بهوية الـArtifact (D-111503) — التفصيل: [D-111502](../engineering/development-environment/cicd/build-strategy.md).

## العواقب (Consequences)

إيجابية: مخرجات متسقة مسندة — لا ادعاء بلا إثبات. سلبية: التطابق الثنائي غير مضمون — مقصود بالحرفية.

## المخاطر (Risks)

Environment Drift (§27) — "Configuration Validation" تعالج.

## الأثر الأمني (Security Impact)

Build Provenance وسلاسل التوريد — والتوقيع (Sigstore) بقراره.

## الأثر التشغيلي (Operational Impact)

القفل والإصدارات الحية كما هي — بلا انقطاع.

## الأثر على الاختبار (Testing Impact)

نتائج متقاربة محلياً وCI — معيار التمثيل السلفي (§18.2 — D-111415).

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111502](../engineering/development-environment/cicd/build-strategy.md).
