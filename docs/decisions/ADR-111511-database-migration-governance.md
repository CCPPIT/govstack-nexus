# ADR-111511: حوكمة ترحيلات قاعدة البيانات (Database Migration Governance)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111511 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §24 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## السياق (Context)

§13: **"تعد Database Migrations من أكثر جوانب النشر حساسية"** — والحرفية الحاكمة: **"يجب ألا يتم تشغيل Django Migrations بصورة عشوائية أو متزامنة من عدة Application Instances"** — والمتطلبات الثمانية والنمط التوسعي-الانكماشي والقواعد الحرجة الست (§13.3: **"لا تفترض أن Database Migration قابلة للتراجع دائماً"** · **"لا تربط Rollback التطبيق تلقائياً بعكس Migration"**) — والجسد: migrations 0001 الوحيدة (مجمدة — فحص آلي — §28: تشغيل Migrations محظور) وسلاسل DBE السلفية.

## بيان المشكلة (Problem)

أي حوكمة migrations تُعتمد بلا خطر بيانات؟

## محددات القرار (Decision Drivers)

الحرفية (لا عشوائية ولا تزامن) · القواعد الست (التراجع غير مضمون) · النمط (Expand-and-Contract) · سلاسل DBE (لا flip) · §28.

## البدائل (Options)

1. **Migrations تلقائية مع النشر** — مرفوض: الحرفية صريحة ("ألا يتم تشغيل... بصورة عشوائية") — والفصل إلزامي.
2. **Rollback يفسر Migrations تلقائياً** — مرفوض: القاعدة 2 حرفياً ("لا تربط Rollback التطبيق تلقائياً بعكس Migration").
3. **بلا حوكمة** — مرفوض: "أكثر جوانب النشر حساسية" — وفقدان البيانات خطر §27 المعلن.

## القرار المقترح (Proposed Decision)

حوكمة **الترحيلات-المنضبطة-غير-العكسية**: المتطلبات الثمانية إطار كل Migration (Review · Authorization · Logging · Rollback Assessment) — والنمط التوسعي-الانكماشي لتغييرات Schema غير المتوافقة — والقواعد الست قيود مطلقة (التراجع غير مضمون · لا عكس تلقائي · تقييم Data Loss · Recovery موثق · اختبار على غير الإنتاجية · مسؤولية Schema معلنة) — والمسار المستقبلي: Migration Job Image بقرار (§8.1 — D-111504) والتنفيذ بعملية مضبوطة — التفصيل: [D-111509](../engineering/development-environment/cicd/migration-governance.md).

## العواقب (Consequences)

إيجابية: لا تلف بيانات — الترحيل مراجع ومأذون وموثق. سلبية: مسار أطول — مقصود لحساسية النطاق.

## المخاطر (Risks)

Database Migration Failure (§27) — "Migration Governance" تعالج حرفياً.

## الأثر الأمني (Security Impact)

Data Loss Risk تقييم مطلق — وبيانات المواطنين محمية (§10.4).

## الأثر التشغيلي (Operational Impact)

migrations 0001 كما هي — أي ترحيل جديد بقرار ومراجعة.

## الأثر على الاختبار (Testing Impact)

اختبار Migrations على غير الإنتاجية — و:memory: الحي نمط العزل.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111509](../engineering/development-environment/cicd/migration-governance.md).
