# استراتيجية الـ Domain–Persistence Mapping (Domain Mapping Strategy)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | استراتيجية التحويل بين المجال والتخزين — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.1-DOC-07 |
| **الخرج المرتبط** | ARD-006/ARD-007 — Domain Mapping (ADR-1071-006) |
| **الإصدار / الحالة** | 1.0 — Proposed (تسوية C-14) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.7.1 — مراجعة معمارية البنية التحتية |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

اعتماد القرار: **Selective Mapping with Domain Independence** — فصل النماذج المعقدة حصراً دون فرض Mapping إضافي على كل كائن بسيط، مع تسوية حالة الوحدة المرجعية القائمة.

## النطاق

- **يشمل:** الخيارات الثلاثة والقرار، تسوية C-14، مبادئ Mapper الستة.
- **لا يشمل:** كتابة Mappers (10.7.5).

## التفاصيل التقنية

### 1) الخيارات الثلاثة والقرار (§10)

| الخيار | التقييم | الحكم |
|---|---|---|
| Direct ORM Usage | بسيط لكنه يربط Domain بالتخزين | مرفوض — يخالف المبدأ الحاكم |
| Separate Domain Models | عزل أعلى بتكلفة Mapping | مسموح عند التعقيد أو المبرر |
| **Selective Mapping** | توازن العزل/التعقيد | ✅ **الافتراضي المعتمد** — لا Mapping إضافي بلا مبرر |

### 2) تسوية C-14 — الوحدة المرجعية القائمة

identity_access تنفذ **فصلاً كاملاً** (User كيان نقي + UserModel + تحويل حقل بحقل في المستودع). الحكم: يبقى كما هو — **مبرره الموثق**: إنه القالب الذي أثبت قابلية الفحص المزدوج (Domain صفرية Django) ويخدم كمرجع تدريبي للوحدات المعقدة. قاعدة التطبيق المستقبلية: Selective Mapping افتراضياً؛ الفصل الكامل عند تعقيد التجمعة أو حماية ثوابت حساسة — والاختيار يوثق في وحدة أصحابها.

### 3) مبادئ Mapper الستة المعتمدة (10.7 §7 — لتنفيذ 10.7.5)

1. لا Domain Entity ترث Django Model إطلاقاً.
2. لا أسماء أعمدة قاعدة داخل Domain.
3. لا تسريب QuerySets إلى Application/Domain.
4. لا فقدان Invariants عند إعادة بناء Aggregate (البناء عبر المصانع/الـ VOs).
5. Serialization/Deserialization صريح ومكتوب.
6. اختبار الـ Mapper في الاتجاهين (domain→record وrecord→domain).

## الاعتماديات

- [django-orm-isolation.md](django-orm-isolation.md) · [repository-strategy.md](repository-strategy.md).
- [../../repository/repository-decisions.md](../../repository/repository-decisions.md) — C-14.

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| اعتماد Mapping Strategy | القرار + C-14 + المبادئ الستة |

## المراجع

1. خطة MVB-PH10.7.1 (§10).
2. [../../decisions/ADR-1071-006-domain-mapping.md](../../decisions/ADR-1071-006-domain-mapping.md).
