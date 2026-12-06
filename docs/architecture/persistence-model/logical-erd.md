# المخطط المنطقي للعلاقات (Logical ERD)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | ERD المنطقي — التجمع المرجعي بمستوى الكيانات — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.4-PM-017 |
| **الخرج المرتبط** | PM-017 — خطوة 10.7.4.11 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.7.4 — تصميم نموذج Persistence |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

إنتاج ERD المنطقي للنطاق المعتمد (identity_access): الكيانات وكائنات القيمة والعلاقات والعددية والاختيارية — بمستوى منطقي دون أنواع فيزيائية.

## النطاق

- **يشمل:** تجمع User المنطقي كاملاً بثوابته، سياساته.
- **لا يشمل:** أنواع PostgreSQL (→ PM-018)؛ تجمعات مرشحة غير معتمدة.

## التفاصيل التقنية

### 1) التجمع المنطقي

```mermaid
erDiagram
    USER {
        uuid id PK "معرّف عام (uuid4)"
        email email "كائن قيمة EmailAddress — فريد"
        first_name varchar "كائن قيمة FullName (جزء)"
        last_name varchar "كائن قيمة FullName (جزء)"
        password_hash varchar "بصمة فقط — لا خام"
        status enum "pending_activation | active | suspended | deactivated"
        created_at timestamptz "UTC دائماً"
        updated_at timestamptz "null حتى أول تعديل"
    }

    DOMAIN_EVENTS {
        string UserRegisteredEvent "في الذاكرة — لا تخزين (D-20)"
        string UserActivatedEvent "في الذاكرة — لا تخزين (D-20)"
    }
```

| العلاقة/السياسة | القرار المنطقي |
|---|---|
| User ↔ EmailAddress / FullName | **تضمين أعمدة** — كائنا قيمة مضمّنان (PM-005) |
| ثوابت التجمع | INV-IA-01..06 — فرض مجالي + تفرد بريدي بقاعدة (PM-010) |
| أحداث المجال | جمع بالذاكرة عبر AggregateRoot — **لا جدول أحداث** (§19 — Outbox عند متطلب D-20) |
| مراجع عابرة مستقبلية | بمعرّف User المستقر — لا FK عابر |
| حذف | حذف فيزيائي عبر قواعد المجال — لا deleted_at (PM-013) |
| تزامن | تحديث ذاتي للحالة — بلا حقل version حالياً (PM-014) |

### 2) عقد التحقق المنطقي (§22.1)

العلاقات بمالك واضح ✓ · لا دوران ✓ · العابرة مقصودة ✓ · حد الاتساق محترم (تجمع أحادي) ✓ · التفرد اللازم موجود (email unique) ✓ · سياسات الحذف مبررة ✓ · **البيانات الحساسة معرّفة**: password_hash (بصمة حصراً) + email (بيانات شخصية — حجب السجلات).

## الاعتماديات

- [../domain/invariants-catalog.md](../domain/invariants-catalog.md) · [entity-persistence-specification.md](entity-persistence-specification.md).
- [../../decisions/ADR-1074-014-domain-event-persistence.md](../../decisions/ADR-1074-014-domain-event-persistence.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| ERD المنطقي مراجَع | §1/§2 (AC-18 §25) |

## المراجع

1. خطة MVB-PH10.7.4 (§22).
2. [physical-erd.md](physical-erd.md) — المستوى الفيزيائي.
