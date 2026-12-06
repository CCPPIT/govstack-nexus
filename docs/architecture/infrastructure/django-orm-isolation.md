# استراتيجية عزل Django ORM (Django ORM Isolation Strategy)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | استراتيجية عزل Django ORM عن طبقات المجال — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.1-DOC-05 |
| **الخرج المرتبط** | ARD-004/005 — Django ORM Isolation (ADR-1071-004) |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.7.1 — مراجعة معمارية البنية التحتية |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

اعتماد القواعد الثماني (§8) لعزل ORM — مع إثبات أنها مطبقة أصلاً في الوحدة المرجعية ومفروضة آلياً.

## النطاق

- **يشمل:** القواعد الثماني بحالة الدليل، تدفق الـ Mapping المرجعي، مسار التطبيق (10.7.3+).
- **لا يشمل:** معايير Models التفصيلية (10.7.3/10.7.4).

## التفاصيل التقنية

### 1) القواعد الثماني — الحالة الفعلية

| # | القاعدة | الدليل القائم |
|---|---|---|
| 1 | ORM Models داخل Infrastructure | models.py في persistence/ حصراً |
| 2 | Domain Entities مستقلة | User كيان نقي — الفحص المزدوج يمنع django |
| 3 | Explicit Mapping عند الحاجة | django_user_repository يحول يدوياً (حقل بحقل) |
| 4 | لا QuerySets تعاد إلى Domain | العقد يتعامل بالكيانات والـ VOs حصراً |
| 5 | لا Signals بديلاً عن Use Cases | صفر signals في الكود — قاعدة 10.5 DOC-04 §4 |
| 6 | لا Business Rules في Model.save() | UserModel تخزين محض — القواعد في Domain |
| 7 | Database Constraints لحماية التكامل | unique/db_index على البريد (النموذج) |
| 8 | مراجعة Query Performance عند الحاجة | سياسة: قياس قبل تحسين (DOC-10 قاعدة 4) |

### 2) التدفق المرجعي المعتمد (§8)

```
Domain Aggregate (User) → Repository Contract (UserRepository)
→ Django Repository Adapter (DjangoUserRepository)
→ Domain/ORM Mapping (حقل بحقل داخل التنفيذ)
→ Django ORM Model (UserModel — db_table=identity_access_users)
→ PostgreSQL
```

### 3) مسار التطبيق

معايير Models وMappers التفصيلية والاختبارات تنفذ في 10.7.3–10.7.5 وفق هذه الاستراتيجية المعتمدة — لا كود في هذه المرحلة (§21).

## الاعتماديات

- [domain-mapping-strategy.md](domain-mapping-strategy.md) · [../domain/aggregate-standards.md](../domain/aggregate-standards.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| اعتماد Django ORM Isolation Rules | القواعد الثماني بأدلة مطابقة + التدفق |

## المراجع

1. خطة MVB-PH10.7.1 (§8).
2. [../../decisions/ADR-1071-004-orm-isolation.md](../../decisions/ADR-1071-004-orm-isolation.md).
