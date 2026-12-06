# ADR-1076-012 — ترجمة أخطاء الـ Persistence (Persistence Error Translation)

| الحقل | القيمة |
|---|---|
| **المعرف** | ADR-1076-012 |
| **الوثيقة التفصيلية** | [persistence-error-translation-specification](../architecture/repository-implementation/persistence-error-translation-specification.md) |
| **المرحلة** | MVB-PH10.7.6 |

## السياق (Context)

§13 تمنع وصول أخطاء ORM الخام للمجال/API وتقدم جدول الترجمة الخمسي — والمرجع يمنع حتى `DoesNotExist` (يرفع `UserNotFoundError` مجالياً) وامتداد ADR-1075-013 (تفريق فشل الترجمة عن البنية).

## بيان المشكلة (Problem Statement)

كيف تترجم أخطاء ORM بمعانٍ آمنة — دون كشف SQL/Credentials/Stack Traces ودون دلو Not Found جامع؟

## محددات القرار (Decision Drivers)

الجدول الخمسي §13 (DoesNotExist · MultipleObjectsReturned · IntegrityError · OperationalError · DatabaseError) · حجب التفاصيل حرفياً · قناة Logging/Observability آمنة (DOC-09) · anti-pattern "كل الأخطاء Not Found" §18 · المغلف القائم 422≠500.

## البدائل (Alternatives)

تسريب الاستثناءات الخام — تكهن بنية وقنوات أمنية · دلو عام (RuntimeError) — يفقد التشخيص والمعنى · **جدول ترجمة معنون + سياق تشخيصي آمن + تفريق تصنيفي**.

## القرار المقترح (Proposed Decision)

الخيار الثالث: **الجدول الخمسي معتمد حرفياً** — DoesNotExist→Resource Not Found؛ MultipleObjectsReturned→Data Integrity/Query Contract Violation؛ IntegrityError→Persistence Constraint Violation؛ OperationalError→Database Availability Failure؛ DatabaseError→Persistence Operation Failure؛ **لا SQL ولا Credentials ولا Internal Stack Traces للمستخدم النهائي** (حرفياً)؛ **تفاصيل تشخيصية داخلية آمنة عبر Logging/Observability** بلا حساسيات (MAP-014/DOC-09)؛ **لا معاملة كل الأخطاء Not Found**؛ فشل الترجمة المجالي مفترق عن فشل البنية (ADR-1075-013) وامتداد NexusError عند أول مستهلك بقرار موثق.

## العواقب (Consequences)

- **إيجابية:** معاني آمنة معنونة؛ تشخيص داخلي غني؛ سطح API نظيف.
- **سلبية:** طبقة ترجمة لكل محول — انضباط مقصود (مكون إلزامي §5.1).
- **التفعيل:** كل محول جديد يضم Error Translation Layer كاملة (D-32).

## الأثر الأمني (Security Impact)

حجب SQL/Credentials/Traces يمنع تكهن البنية وتسريب بيانات الاتصال؛ السجلات الآمنة لا تتحول قناة تسريب.

## الأثر الأدائي (Performance Impact)

الترجمة عند الفشل حصراً — المسار السعيد بلا كلفة إضافية تذكر.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24).
