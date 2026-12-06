# ADR-1397: سياسة الوصول لقاعدة البيانات (Database Access Policy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1397 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## السياق (Context)

§9.3 قواعد الوصول (مراجعة الصلاحيات · المراجعة الدورية) و§17 (Network Access Restrictions · Access Monitoring) — **والقائم**: الوصول التطبيقي عبر psycopg/ORM حصراً (بلا SQL خام — فحص آلي raw SQL 0) + الوصول البشري التشخيصي عبر psql بالحاوية + المنفذ 5432 معلن للمضيف للتطوير فقط + شبكة compose داخلية للخدمات — وUncontrolled Database Access **Critical** — و§25 (لا Firewall ولا منافذ).

## بيان المشكلة (Problem)

أي سياسة وصول تُعتمد رسمياً (تطبيقي · بشري · شبكي) وكيف تُدار؟

## محددات القرار (Decision Drivers)

Critical الحرفية · الحرفية §19 ("لا تغيير خدمات Windows أو المنافذ أو Firewall دون موافقة") · القائم الحي · §25 · BE-016 (مصدر الحقيقة الخلفي).

## البدائل (Alternatives)

1. **إغلاق منفذ 5432 الآن** — مرفوض: §25 (فتح/إغلاق منافذ) + الأداة الرسومية المستقبلية قد تحتاجه.
2. **وصول بشري مباشر بالبيانات الإنتاجية** — مرفوض: Critical + قاعدة §7.
3. **بلا سياسة** — مرفوض: Critical صريحة — السياسة إلزامية.

## القرار المقترح (Proposed Decision)

سياسة **القنوات الثلاث**: التطبيقي (ORM حصراً — بلا SQL خام، آلياً محفوظ) · التشخيصي (psql بالحاوية — أثناء التطوير) · الشبكي (شبكة compose للخدمات + منفذ المضيف للتطوير حصراً؛ بيئات النشر بقراراتها) — ومراجعة الصلاحيات الدورية بقرار مع مراحل Security — التفصيل: [DBE-007](../engineering/development-environment/database/access-control-specification.md) و[DBE-015](../engineering/development-environment/database/security-specification.md).

## العواقب (Consequences)

إيجابية: قنوات محكومة وموثقة — Critical مغطاة. سلبية: القيود الشبكية النهائية معلقة ببيئات النشر.

## المخاطر (Risks)

Uncontrolled Database Access (**Critical**) — القنوات الثلاث تعالج.

## الأثر الأمني (Security Impact)

بلا مسارات وصول ظلية — كل قناة موثقة ومقيدة.

## الأثر التشغيلي (Operational Impact)

docker exec psql مسار التشخيص الوحيد — قابل للتدقيق.

## الأثر على الاختبار (Testing Impact)

اختبارات بلا وصول شبكة — عزل كامل.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [DBE-007](../engineering/development-environment/database/access-control-specification.md).
