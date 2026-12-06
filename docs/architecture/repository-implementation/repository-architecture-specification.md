| **عنوان الوثيقة** | مواصفة معمارية المستودعات (Repository Architecture) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.6-REP-001 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.6 |

## الغرض

تثبيت تعريف نمط المستودع (Repository Pattern) وموقعه المعماري ومسؤولياته العشر داخل GOVSTACK NEXUS — فصل واضح بين Domain Logic وApplication Logic وDatabase Persistence بحيث تتعامل الطبقات الداخلية مع البيانات عبر **عقود واضحة** دون اعتماد مباشر على Django ORM أو PostgreSQL.

## النطاق

- **يشمل:** تعريف المستودع · الموقع المعماري · المسؤوليات العشر · القاعدة المعمارية الحاكمة · الوضع القائم المرجعي.
- **لا يشمل:** تنفيذ مستودعات جديدة (§23) · نماذج أو ترحيلات أو قاعدة بيانات · حالات استخدام أعمال.

## التفاصيل التقنية

### 1) التعريف

المستودع نمط معماري يوفر واجهة للتعامل مع البيانات **كمجموعة من كائنات المجال** — بدلاً من أن تتعامل Application Layer مباشرة مع Django ORM (`GovernmentService.objects.get(id=service_id)`) تتعامل مع عقد المستودع (`government_service_repository.get_by_id(service_id)`) ويُنفذ الفعل عبر ORM داخل Infrastructure Layer.

### 2) الموقع المعماري

```
PRESENTATION (Django REST Framework)
        │
APPLICATION (Use Cases / Commands · Application Services · Repository Contracts)
        │  ← Repository Interface (عقد المجال/التطبيق)
INFRASTRUCTURE (Django ORM Repository · Persistence Mapper · ORM Models · Database Access)
        │
POSTGRESQL
```

**القاعدة المعمارية:** Application تعتمد على Repository Contracts وInfrastructure تنفذها؛ **المجال لا يعتمد Django ORM ولا اتصالات قاعدة البيانات ولا أطر HTTP** (مفروض بـ FORBIDDEN_DOMAIN — MAP-001 §2.3).

### 3) المسؤوليات العشر

1. استرجاع Domain Aggregates · 2. حفظ تغييرات التجمعات · 3. الإزالة وفق قواعد الحذف المعتمدة · 4. إعادة بناء كائنات المجال · 5. صيانة حدود التجمع · 6. التنسيق مع Persistence Mappers · 7. ترجمة أخطاء Persistence · 8. دعم الاتساق المعاملي · 9. منع تسريب ORM · 10. صيانة قابلية الاختبار.

### 4) الوضع القائم (المرجع المعتمد)

`UserRepository` عقد في `domain/repositories/` ينفذه `DjangoUserRepository` في `infrastructure/persistence/repositories/` عبر أساس `DjangoRepository` (to_entity/to_record) — C-14/C-18/D-32: كل مستودع جديد يُحتذى بهذا النمط عند subphase تنفيذه.

## الاعتماديات

- [MAP-001](../mapper/mapper-architecture-specification.md) — الموضع المعماري للـ Mapper والمستويات الأربعة.
- [MAP-002/003](../mapper/domain-to-persistence-mapping-standard.md) — اتجاهتا الترجمة التي ينفذها المستودع.
- [ORM-011](../orm/repository-integration-standard.md) — تكامل المستودعات مع ORM.
- ADR-1076-001 (موقع العقود) · ADR-1076-002 (حدود التجمعات) · ADR-1076-004 (استراتيجية المحول).

## معايير القبول

- AC-01: معمارية المستودع موثقة بهذه الوثيقة (التعريف + الموقع + المسؤوليات العشر).
- AC-02: موقع العقود محسم بقرار موحد (ADR-1076-001 + C-19).

## المراجع

1. خطة MVB-PH10.7.6 (§1 الهدف التنفيذي · §2 المعمارية).
2. [repository-decisions](../repository/repository-decisions.md) — C-19 · D-32.
3. [MAP-016](../mapper/mapper-testing-specification.md) — اختبارات الحدود المعمارية.
