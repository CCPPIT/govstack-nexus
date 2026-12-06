# مواصفة معايير Aggregates (Aggregate Design Standards)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معايير تصميم التجمعات وحدود الاتساق — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.6-DOC-07 |
| **الخرج المرتبط** | DA-007 — Aggregate Design Standards |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.6 — هندسة طبقات Domain وApplication |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

اعتماد قواعد تصميم التجمعات: حد الاتساق، الجذر، الحجم، الأحداث — منعاً للتجمعات العملاقة والمراجع العابرة للحدود.

## النطاق

- **يشمل:** قواعد التصميم الثماني، النموذج المنفذ، الحالات المستقبلية.
- **لا يشمل:** ثوابت المجال كفهرس (DOC-08).

## التفاصيل التقنية

### 1) قواعد التصميم الثماني المعتمدة

1. **جذر واحد لكل تجمعة** يرث `AggregateRoot` — نقطة الدخول الوحيدة للتغيير.
2. الكائنات الداخلية تُعدّل **عبر سلوك الجذر** لا من الخارج.
3. المرجع بين تجمعتين **بالمعرّف** (ID) لا بمرجع كائن مباشر.
4. حجم التجمعة يعكس **قواعد الاتساق الفعلية** — لا إغراق كائنات في تجمعة واحدة (§6.3 حرفياً).
5. الثوابت العابرة لكائنات التجمعة تُحقق في الجذر أو Domain Service.
6. الأحداث تولد داخل الجذر عبر `register_event` وتسحب بعد الحفظ عبر `collect_events` (النموذج: User.register → UserRegisteredEvent).
7. كل تجمعة لها مستودع عقد واحد (جذر حصراً — لا مستودعات للأطفال الداخليين).
8. المجلد `aggregates/` reserved للجذور الإضافية المستقبلية (ملاحظة القالب المنفذ).

### 2) النموذج المنفذ المرجعي

```
User Aggregate (جذر واحد)
├── User (Root — entities/user.py)
├── EmailAddress (VO) · FullName (VO) · UserStatus (enum)
├── PasswordPolicy (خدمة قيمة ثابتة)
└── أحداث: UserRegisteredEvent · UserActivatedEvent
```

### 3) مثال §6.3 المستقبلي (توضيحي — لا كود)

GovernmentService (Root) + ServiceRequirement + ServiceLifecycle + ServiceMetadata — يُصمم عند اعتماد سياقه وفق القواعد الثماني أعلاه ودرس الاتساق الفعلي.

## الاعتماديات

- [domain-modeling-standards.md](domain-modeling-standards.md) · [domain-events-catalog.md](domain-events-catalog.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| تعريف Aggregate Design Rules | القواعد الثماني + النموذج المنفذ |

## المراجع

1. خطة MVB-PH10.6 (§6.3).
2. [../../../apps/backend/modules/identity_access/domain/entities/user.py](../../../apps/backend/modules/identity_access/domain/entities/user.py).
