# ADR-1076-013 — الترقيم والتصفية (Pagination & Filtering)

| الحقل | القيمة |
|---|---|
| **المعرف** | ADR-1076-013 |
| **الوثيقة التفصيلية** | [pagination-filtering-specification](../architecture/repository-implementation/pagination-filtering-specification.md) |
| **المرحلة** | MVB-PH10.7.6 |

## السياق (Context)

§15 تشترط استراتيجية ترقيم وتصفية واضحة للقراءات وتحظر QuerySet كعقد عام وأسماء حقول من المستخدم — وقراءات العرض تخدم بQuery Services (ADR-1076-008/MAP-013).

## بيان المشكلة (Problem Statement)

كيف تُرقَّم وتُصفّى المجموعات بأمان — بلا حقن حقول/ترتيب وبلا تسريب QuerySet؟

## محددات القرار (Decision Drivers)

الخيارات الخمسة §15 (Offset · Cursor · Filter DTOs · Sorting Whitelist · Maximum Page Size) · المحظوران حرفياً · ORM-011/013 · حجب 10.5.

## البدائل (Alternatives)

Offset للجميع — انحطاط على المجموعات الكبيرة المتغيرة (صفحات مكررة/كلفة OFFSET) · تمرير QuerySet للعرض — تسريب ورفض حرفي · **خيار لكل قراءة وفق حجمها واستقرارها + Whitelist + سقف صفحة**.

## القرار المقترح (Proposed Decision)

الخيار الثالث: الخيارات الخمسة معتمدة — **Cursor للمجموعات الكبيرة/المتغيرة وOffset للصغيرة المستقرة** (يحدد لكل قراءة وقت تفعيلها — D-32)؛ **Filter DTOs صريحة** لا سلاسل حرة؛ **Sorting Whitelist** عبر جداول تحويل معتمدة ورفض تصنيفي لغيرها؛ **Maximum Page Size** سقف قاهر؛ **لا تمرير Django QuerySet إلى Application/Presentation كعقد عام** ولا **أسماء حقول ORM أو أوامر ترتيب من المستخدم مباشرة** (حرفياً).

## العواقب (Consequences)

- **إيجابية:** ترقيم آمن ومستقر الأداء؛ سطح تصفية محدد قابل للتوثيق.
- **سلبية:** جداول تحويل تُصان لكل قراءة — كلفة أمان مقصودة.
- **التفعيل:** أول قراءة مجمّعة تعتمد استراتيجيتها وWhitelistها في subphase تنفيذها.

## الأثر الأمني (Security Impact)

إغلاق حقن الترتيب/التصفية (exposure عبر أسماء أعمدة) وسقف الصفحة يمنع استنزاف الموارد (DoS صفحات عملاقة).

## الأثر الأدائي (Performance Impact)

Cursor يثبت الكلفة بغض النظر عن العمق؛ السقف والفهارس (PM-011) يضبطان أسوأ حالة مقاساً (ORM-013).

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24).
