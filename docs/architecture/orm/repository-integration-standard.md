# معيار تكامل المستودعات (Repository Integration Standard)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معيار عقود وتنفيذات المستودعات مع ORM — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.3-ORM-010 |
| **الخرج المرتبط** | ORM-010 — خطوة 10.7.3.8 (تكامل المستودعات) |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.7.3 — معايير هندسة Django ORM |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

تثبيت أن المستودعات تجريد Persistence للتجمعات وحالات الاستخدام — العقود في الداخل والتنفيذ في البنية التحتية — بالقواعد الست وسياسة القراءات.

## النطاق

- **يشمل:** العقد المفهومي، القواعد الست، سياسة قراءات الاستخدام البسيط.
- **لا يشمل:** مستودعات أعمال فعلية جديدة (§22 — Implementing business repositories غير مصرح).

## التفاصيل التقنية

### 1) عقد المستودع (§10.1)

واجهات المستودعات تنتمي للطبقات الداخلية (domain/repositories — المرجع: UserRepository ABC) والتنفيذات للبنية التحتية (infrastructure/repositories — المرجع: DjangoUserRepository)؛ مثال الخطة المفهومي (OrganizationRepository بget_by_id/save) **شبه-كود استعراضي** — والأسلوب الفعلي يتبع اصطلاحات Python typing والتجريد المعتمدة بالمشروع (ABC + type hints القائمة).

### 2) القواعد الست (§10.2)

لا مستودع عام لكل جدول آلياً · **المستودعات حول جذور التجمعات حصراً (Aggregate Roots)** (Selective — ADR-1071-005) · تفاصيل Persistence خارج المجال · **لا إعادة QuerySets إلى كود المجال** · **لا تسرّب كائنات ORM عبر عقود التطبيق** · تحديد مسؤوليات المعاملات صراحة (→ ORM-011).

### 3) قراءات الاستخدام البسيط (§10.3)

ليست كل قراءة تحتاج مستودع مجال — حالات القراءة البسيطة قد تستخدم **Query Services متخصصة أو نماذج قراءة محسّنة** — دعم CQRS الخفيف **دون قواعد منفصلة أو Event Sourcing** (حرفياً — متسق مع ADR-1071-009 وD-21).

## الاعتماديات

- [../infrastructure/repository-strategy.md](../infrastructure/repository-strategy.md) · [../domain/repository-contracts.md](../domain/repository-contracts.md).
- [../../decisions/ADR-1073-010-repository-implementation-standards.md](../../decisions/ADR-1073-010-repository-implementation-standards.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| معايير تكامل المستودعات | §1/§2/§3 (AC-11 §20) |

## المراجع

1. خطة MVB-PH10.7.3 (§10).
2. [../../decisions/ADR-1073-010-repository-implementation-standards.md](../../decisions/ADR-1073-010-repository-implementation-standards.md).
