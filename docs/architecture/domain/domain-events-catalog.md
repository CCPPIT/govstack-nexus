# فهرس أحداث المجال (Domain Events Catalog)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | فهرس أحداث المجال واستراتيجية الأحداث — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.6-DOC-13 |
| **الخرج المرتبط** | DA-013 — Domain Events Catalog |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.6 — هندسة طبقات Domain وApplication |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

توثيق الأحداث المنفذة والقواعد الخمس والتمييز بين أنواع الأحداث الثلاثة — **دون إنشاء أحداث لكل عملية صغيرة** (قيد §22 صريح).

## النطاق

- **يشمل:** الفهرس، القواعد، الأنواع الثلاثة، موثوقية النشر.
- **لا يشمل:** Event-Driven Architecture كاملة (نطاق §18).

## التفاصيل التقنية

### 1) فهرس الأحداث المنفذة (identity_access)

| الحدث | الحمولة | متى يولد | المستهلكون |
|---|---|---|---|
| UserRegisteredEvent | aggregate_id · occurred_at · email | User.register (داخل الجذر) | لا شيء بعد — موثق (Audit/Notifications مستقبلاً) |
| UserActivatedEvent | aggregate_id · occurred_at · email | تفعيل الحساب | لا شيء بعد |

كلاهما `@dataclass(frozen=True, kw_only=True)` يرث DomainEvent — أسماء **ماضية** وحمولة **موثقة ومحددة**.

### 2) القواعد الخمس المعتمدة (§6.6)

1. أسماء الأحداث تعبر عن **حدث وقع في الماضي**.
2. لا أحداث بديلاً عن استدعاء العمليات العادية دون حاجة.
3. **Event Payload معرف بوضوح** ويدخل هذا الفهرس قبل الكود.
4. **Idempotency** إلزامية عند المعالجة (المعالج يتحمل التكرار بأمان).
5. **سياسة Versioning للأحداث** — الأساس: حقول جديدة اختيارية فقط؛ كسر الحمولة = حدث جديد باسم/إصدار (تفصيل الإصدار مع أول استهلاك عابر للسياقات — D-21).

### 3) الأنواع الثلاثة وحدودها (§10)

| النوع | الغرض | القاعدة |
|---|---|---|
| Domain Event | حقيقة داخل المجال | داخل الوحدة — كما في الفهرس |
| Application Event | تنسيق على مستوى Application | عند أول متطلب تنسيق فعلي |
| Integration Event | رسالة لسياق/نظام خارجي | **لا يخرج Domain Object الداخلي** — تحويل لعقد Integration مستقل إلزامي |

### 4) موثوقية النشر (§10.1)

عند أول نشر بالتزامن مع الحفظ: **Transactional Outbox Pattern** يُدرس ويُعتمد بـ ADR — لا وسيط رسائل في كل عملية منذ البداية (D-20 مؤجل). اليوم: collect_events بعد الحفظ في المعالج (نقطة الربط المستقبلية موثقة في الكود نفسه).

## الاعتماديات

- [aggregate-standards.md](aggregate-standards.md) · [context-map.md](context-map.md).
- [../../repository/repository-decisions.md](../../repository/repository-decisions.md) — D-20/D-21.

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| تحديد Domain Events Strategy | الفهرس + القواعد الخمس + الأنواع الثلاثة |

## المراجع

1. خطة MVB-PH10.6 (§6.6، §10).
2. [../../../apps/backend/modules/identity_access/domain/events/user_events.py](../../../apps/backend/modules/identity_access/domain/events/user_events.py).
