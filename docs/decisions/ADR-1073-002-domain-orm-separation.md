# ADR-1073-002 — فصل المجال–ORM (Domain–ORM Separation)

| الحقل | القيمة |
|---|---|
| **المعرف** | ADR-1073-002 |
| **الوثيقة التفصيلية** | [domain-orm-separation-standard](../architecture/orm/domain-orm-separation-standard.md) |
| **المرحلة** | MVB-PH10.7.3 |

## السياق (Context)

§2/§4 تفرض أن ORM مترجم Persistence لا مالك قواعد أعمال، وأن كيان المجال لا يرث Django Model — والفصل منفذ فعلاً في المرجع (فحص مزدوج: صفر Django في المجال).

## بيان المشكلة (Problem Statement)

كيف يبقى الفصل قانوناً ثابتاً مع نمو الوحدات، دون أن تحوّل قوى الملاءمة المجال إلى ظل للـ ORM؟

## محددات القرار (Decision Drivers)

قائمة الحظر الحرفية (django.db.models · Models · QuerySet · Managers · migrations · drivers · connection objects) · جدول §2.2 · الفحص المزدوج القائم · قيود §22.

## البدائل (Alternatives)

Active Record (كيانات ترث Models) — أبسط للبدء ويسرّب كل شيء · Data Mapper كامل إلزامي — عزل أعلى بتكلفة ثابتة على كل كائن · **فصل مفروض آلياً + Selective Mapping**.

## القرار المقترح (Proposed Decision)

الخيار الثالث: قائمة الحظر السباعية قانون مفروض آلياً (validate-backend-layers + tests/architecture — المصفوفة FORBIDDEN_DOMAIN)؛ جدول §2.2 معتمد (Application بلا ORM افتراضياً؛ Presentation عبر الواجهات؛ الاختبارات حسب نوعها)؛ خيار Mapping يبقى Selective (ADR-1071-006/C-14) — ومعيار الفصل يسري على الاتجاهين.

## العواقب (Consequences)

- **إيجابية:** مجال قابل للاختبار بلا قاعدة؛ حظر آلي لا ثقافي؛ اتساق مع 10.6/10.7.1 كاملاً.
- **سلبية:** كود ترجمة إضافي عند المفصول — ثمن مقصود.
- **الامتداد:** أي استثناء مستقبلي يفتح ADR منفصلاً — لا استثناءات صامتة.

## الأثر الأمني (Security Impact)

فصل الطبقات يمنع تسريب معاملات ORM الخام إلى سطح API عبر كيانات مجال مشتركة — سطح هجوم أصغر.

## الأثر الأدائي (Performance Impact)

حد الترجمة قد يضيف رحلة تحويل ثابتة — مهملة أمام قابلية تحسين مسارات القراءة عبر Query Services دون لمس المجال.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §23).
