# ADR-11193: استراتيجية الإيقاف الآمن (Safe Shutdown Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11193 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.8 — ضمن 11.1 |

## السياق (Context)

§14.1 السباعي (ينتهي **Preserve Persistent Data**) و§14.2 الفئات التسع بقاعدتيها المطلقتين: **"Named Volumes: Preserve by Default"** و**"Database Data: Never Automatically Delete"** — والجسد: docker-down بلا -v حرفياً + clean ("لا يمس الملفات المصدرية أبداً" — Temporary/Cache حصراً) — والقاعدة الحرجة ل11.1.7 — و§24.

## بيان المشكلة (Problem)

أي استراتيجية إيقاف وتنظيف تُعتمد بحماية مطلقة للبيانات؟

## محددات القرار (Decision Drivers)

القاعدتان المطلقتان · Accidental Data Deletion (**Critical**) · الجسد الآمن القائم · المستويات الأربعة (§15.3) · §24.

## البدائل (Options)

1. **stop.ps1/clean.ps1 جديدان الآن** — مرفوض: §24 — بقرار التنفيذ.
2. **docker compose down -v للنظافة الكاملة** — مرفوض: القاعدتان المطلقتان وتحذير §18 (سلفاً) — ممنوع دون مراجعة.
3. **إيقاف قسري متوازٍ** — مرفوض: يخالف التدرج السباعي والتحقق.

## القرار المقترح (Proposed Decision)

استراتيجية **الإيقاف-التدريجي-الحافظ**: التسلسل السباعي نمط الاعتماد — التنظيف بفئاته التسع (Never/Preserve/After Verification/Only When Appropriate) — وكل عملية Destructive بموافقة صريحة وتأكيد (المستوى الرابع) — وdev:stop/dev:clean توثيق بقرار معتمد — و`down -v` استثناء محمي بمراجعة ونسخة سلفاً — التفصيل: [LDW-010](../engineering/development-environment/workflow/shutdown-cleanup-design.md).

## العواقب (Consequences)

إيجابية: Critical معالج بقواعد مطلقة موثقة. سلبية: بلا أداة إيقاف موحدة جديدة — الجسد يغطي.

## المخاطر (Risks)

Accidental Data Deletion (**Critical — §23**) — Safe Cleanup Policies تعالج جذرياً.

## الأثر الأمني (Security Impact)

حماية البيانات = أمن مستمر — لا فقدان بحذف غير مقصود.

## الأثر التشغيلي (Operational Impact)

docker-down/clean القائمان آمنان حرفياً — النمط يتوثق.

## الأثر على الاختبار (Testing Impact)

:memory: — لا بيانات اختبارية تحذف أصلاً.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [LDW-010](../engineering/development-environment/workflow/shutdown-cleanup-design.md).
