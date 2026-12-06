# ADR-111508: معمارية البيئات (Environment Architecture)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111508 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §24 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## السياق (Context)

§10.1 الخماسية (Local · Development · Testing · Staging · Production) والعزل الثماني (§10.3) والحرفية: **"يجب منع استخدام Production Credentials في بيئات Development أو Testing"** و§10.4 (منع نسخ بيانات المواطنين — الأصل Synthetic) — **والجسد الحي**: البيئات الثلاثية (development · staging · production) **موجودة فعلاً** بinfrastructure/environments (README + .env.example آمنة — سلف CFG) وLocal والTesting حيتان (settings ×5 — :memory:) — وفجوة staging.py الموثقة سلفاً.

## بيان المشكلة (Problem)

أي معمارية بيئات تُعتمد فوق الموجود؟

## محددات القرار (Decision Drivers)

الخماسية · العزل الثماني · الحرفيتان (الاعتمادات وبيانات المواطنين) · الجسد (الثلاثية موجودة فعلاً) · سلف CFG-002 (لا flip).

## البدائل (Options)

1. **بيئة واحدة جامعة** — مرفوض: الخماسية صريحة ("وفق مسؤولياتها") — وسلاسل الفصل الحاسمة سلفاً.
2. **Production Credentials بالتطوير** — مرفوض: الحرفية صريحة ("يجب منع استخدام") + CFG-002 المطلق.
3. **بيانات حقيقية بالاختبار** — مرفوض: §10.4 صريح ("لا يجوز نسخ... دون أساس قانوني") — الأصل Synthetic.

## القرار المقترح (Proposed Decision)

معمارية **البيئات-الخمسية-المجسدة**: الثلاثية القائمة (environments ×3 — سلف CFG معتمدة نمطاً) + Local والTesting الحيتان — والعزل الثماني إطار كل بيئة — والحرفيتان قيدان مطلقان (لا Production Credentials بالتطوير/الاختبار · الأصل Synthetic) — وإكمال فجوة staging.py عند أول نشر Staging بقرار (السلف) — التفصيل: [D-111506](../engineering/development-environment/cicd/environment-architecture.md).

## العواقب (Consequences)

إيجابية: البنية موجودة فعلاً — الاعتماد تأكيد لا إنشاء. سلبية: بلا نشر فعلي — البيئات تعريفاً حصراً الآن.

## المخاطر (Risks)

Environment Drift (§27) — "Configuration Validation" تعالج.

## الأثر الأمني (Security Impact)

الحرفيتان قيدا التصميم — والأسرار الآمنة بالقوالب.

## الأثر التشغيلي (Operational Impact)

القوالب الثلاث الحية كما هي — أي إعداد بقرار.

## الأثر على الاختبار (Testing Impact)

:memory: الحي نمط العزل — Testing معتمدة نمطاً.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111506](../engineering/development-environment/cicd/environment-architecture.md).
