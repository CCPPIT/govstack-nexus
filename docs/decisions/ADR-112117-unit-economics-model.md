# ADR-112117: تأجيل نموذج اقتصاديات الوحدة (Unit Economics Model)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112117 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.21 — ضمن 11.1 |

## السياق (Context)

المقاييس السبعة (Cost per Tenant..Cost per Successful Deployment) — **"يجب توحيد تعريف المقام والفترة الزمنية حتى تكون المؤشرات قابلة للمقارنة"** — و**"هذه مؤشرات تحليلية، ويجب تحديد تعريف Active User وService Usage بدقة قبل المقارنة"** — والجسد: صفر مقامات فعلية.

## بيان المشكلة (Problem Statement)

هل تُنشر مؤشرات وحدة بمقامات غير موحدة؟

## محددات القرار (Decision Drivers)

الحرفيتان (توحيد المقام · التعريف بدقة) · المقاييس السبعة · R-112103 (Incorrect Cost Allocation) · Gate 5.

## البدائل (Options Considered)

1. **نشر مؤشرات فوراً بمقامات تقديرية** — مرفوض: "يجب توحيد تعريف المقام والفترة الزمنية حتى تكون المؤشرات قابلة للمقارنة" حرفياً.
2. **إهمال Unit Economics** — مرفوض: Cost per Tenant/Active User مطلوبة (FIN-013/KPIs).
3. **اعتماد المقاييس وقواعد المقام** — مقبول: السبع بمقامات معتمدة عند البيانات.

## القرار (Decision) والمسوغة (Rationale)

اعتماد نموذج Unit Economics (المقاييس السبعة) توثيقياً — والمقامات موحدة ومعتمدة قبل أي نشر — والتفعيل بعد بيانات (Gate 5) — التفصيل: [../finops/unit-economics-specification.md](../finops/unit-economics-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: مقارنات مسندة لا مضللة — قرارات سليمة. سلبية: بلا مؤشرات — القياس توثيقي.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا مقاييس منشورة.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../finops/unit-economics-specification.md](../finops/unit-economics-specification.md).
