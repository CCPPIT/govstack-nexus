# ADR-11131: اختيار عميل PostgreSQL (PostgreSQL Client Selection)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11131 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 |

## السياق (Context)

§12 حرفياً: أدوات **"لإدارة PostgreSQL دون منح المطور صلاحيات إنتاجية"** — الاحتياجات الست والمرشحون الثلاثة (psql · pgAdmin · DBeaver) — **"لا يلزم تثبيت جميع هذه الأدوات؛ يتم اختيار ما يلبي احتياجات العمل"**.

## بيان المشكلة (Problem)

أي عميل يُختار متى، وكيف يبقى الاختيار بلا تثبيت الآن؟

## محددات القرار (Decision Drivers)

"Required" ب§6.1 لكن الاختيار داخلي · §23 (Installing PostgreSQL محظور) · Simplicity First · حاجة فعلية تظهر مع اعتماد استراتيجية القاعدة المؤجلة (DERS-006 §8.2).

## البدائل (Alternatives)

1. **تثبيت pgAdmin افتراضياً** — مرفوض: أثقل الحاجات الثلاث بلا حاجة مثبتة.
2. **تثبيت الثلاثة جميعاً** — مرفوض: الحرفية صريحة بالخلاف.
3. **لا عميل نهائياً** — مرفوض: Required §6.1 — يظهر عند أول حاجة إدارة معتمدة.

## القرار المقترح (Proposed Decision)

الاختيار **مؤجل بمعاييره الموثقة**: psql مرشح الأول (سكربتي وخفيف — يوافق Automation §2) · pgAdmin مرشح رسومي · DBeaver متعدد-المحركات بلا حاجة حالية — الاعتماد بقرار بعد تقييم القاعدة المؤجل وDevice Audit — التفصيل: [WSA-010](../engineering/development-environment/workstation/database-tooling-specification.md).

## العواقب (Consequences)

إيجابية: لا حمل برمجي زائد الآن. سلبية: إدارة القاعدة اليدوية متاحة عبر env/compose فقط حتى القرار.

## المخاطر (Risks)

انحلال أدوات فردية غير معتمدة — بوابة القرار تعالج.

## الأثر الأمني (Security Impact)

**"دون منح المطور صلاحيات إنتاجية"** حرفياً — العميل المحلي أذوناته محلية حصراً.

## الأثر التشغيلي (Operational Impact)

healthcheck وenv القائمة تكفي التشغيل الحالي.

## الأثر على الاختبار (Testing Impact)

الاختبارات بلا عميل خارجي (:memory:) — لا أثر.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [WSA-010](../engineering/development-environment/workstation/database-tooling-specification.md).
