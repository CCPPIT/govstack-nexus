# معمارية خدمات الاستعلام (Query Services Architecture)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية خدمات الاستعلام |
| **معرف الوثيقة** | MVB-PH10.7.10-QS-001 |
| **الإصدار / الحالة** | v1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق الهندسة — GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH10.7.10 |

## الغرض

تأسيس معمارية خدمات الاستعلام من الدرجة المؤسسية التي توفر استرجاع بيانات **فعالاً وآمناً وقابلاً للصيانة والتوسع** عبر GOVSTACK NEXUS (§1) — بفصل واضح بين: **عمليات الكتابة** (تغييرات حالة الأعمال)، **عمليات القراءة** (استرجاع وعرض البيانات)، **منطق المجال** (قواعد الأعمال وثوابته)، **بنية الاستمرارية** (وصول القاعدة وتنفيذ الاستعلامات) — دون تعقيد معماري غير ضروري.

## النطاق

تصميم معماري فقط (المرحلة 10.7.10 — §25): لا ORM Models جديدة · لا جداول · لا Migrations · لا فهارس PostgreSQL · لا Redis · لا بنية كاش · لا قاعدة قراءة منفصلة · لا محرك بحث · لا Event Sourcing · لا CQRS موزع · **لا نقاط نهاية استعلام موجهة للأعمال** — الحكم على كل تنفيذ لاحق وفق §27 (المرحلة 10.7.11) وبواباته.

## التفاصيل التقنية

### 1) الموقع المعماري (§3.1)

خدمات الاستعلام تنتمي إلى **حدود القراءة بين التطبيق والبنية (Application/Infrastructure Read Boundary)**:

- **العقود** تُعرّف في طبقة التطبيق المواجهة الداخلية — اتساق تام مع **C-19/ADR-1076-001** (عقود القراءة المرتبطة بتنسيق Use Cases في طبقة التطبيق).
- **التنفيذات (Django ORM Implementations)** في طبقة البنية Infrastructure.
- **المجال لا يعتمد إطلاقاً**: لا Django ORM ولا QuerySets ولا SQL ولا تطبيقات استعلام خاصة بقاعدة البيانات في طبقة المجال (حرفياً §3.1) — اتساق معيار فصل المجال-ORM (ORM-001) وقرار REP-009 (ADR-1076-008 — CQRS خفيف المعلن في 10.7.6).

### 2) التدفق المعماري (§3.2 حرفياً)

المسار النازل: **PRESENTATION LAYER → API Endpoint / View → Application Read Handler → Query Service Contract → Infrastructure Query Service → Django ORM → PostgreSQL** — والنتيجة تعود عبر **Read Projection → Application DTO → API Response** (مسار صاعد معكوس).

### 3) القواعد المعمارية السبع (§3.3 حرفياً)

1. خدمات الاستعلام **لا تنفذ تغييرات حالة أعمال** إطلاقاً.
2. **لا تتجاوز التخويل** Authorization — فلتر التخويل قبل الإرجاع.
3. **لا تكشف سجلات قاعدة البيانات الخام** كعقود API عامة.
4. **لا تسرب QuerySets من Django إلى طبقة المجال**.
5. استعلامات القراءة **لا تحمل Aggregates كاملة** إلا إذا طلبت حالة الاستخدام ذلك.
6. **تحترم ملكية Bounded Context** — كل سياق خدمات استعلامه.
7. الوصول العابر للسياقات **بعقود تكامل معتمدة صراحة أو Read Models** (اتساق REP-012/C-17).

## الاعتماديات

- [../repository-implementation/read-write-separation-specification.md](../repository-implementation/read-write-separation-specification.md) — REP-009 (الجذر المعلن 10.7.6).
- [../repository-implementation/cross-context-data-access-rules.md](../repository-implementation/cross-context-data-access-rules.md) — REP-012.
- [../orm/domain-orm-separation-standard.md](../orm/domain-orm-separation-standard.md) — فصل المجال عن ORM.
- [../unit-of-work/unit-of-work-contract-specification.md](../unit-of-work/unit-of-work-contract-specification.md) — UOW-002 (حد الكتابة).
- C-19 · C-22 · D-21 · D-27 · D-32 · D-36 في [../../architecture/repository/repository-decisions.md](../repository/repository-decisions.md).

## معايير القبول

- AC-01: الموقع المعماري لخدمات الاستعلام موثق (التدفق السباعي النازل والصاعد §3.2).
- AC-02: حدود القراءة/الكتابة منفصلة بوضوح (جدول §4 في QS-002).
- AC-08: استقلالية طبقة المجال عن Django ORM محفوظة (فحص آلي — صفر queryset في domain/).
- AC-23: لا تغييرات قاعدة بيانات أو بنية غير مصرح بها (فحص آلي §25).

## المراجع

1. مواصفة المرحلة 10.7.10 (§1، §2، §3).
2. [ADR-10710-001](../../decisions/ADR-10710-001-query-services-architectural-position.md) · [ADR-10710-002](../../decisions/ADR-10710-002-read-vs-write-separation.md).
3. [../../orm/query-performance-standard.md](../orm/query-performance-standard.md) — ORM-013.
