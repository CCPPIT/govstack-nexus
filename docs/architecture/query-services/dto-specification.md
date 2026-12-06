# مواصفة DTO وإسقاط الاستجابة (DTO & Response Projection Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة DTO وإسقاط الاستجابة |
| **معرف الوثيقة** | MVB-PH10.7.10-QS-006 |
| **الإصدار / الحالة** | v1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق الهندسة — GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH10.7.10 |

## الغرض

توثيق حدود **DTO** — تحويل خرج خدمة الاستعلام إلى DTO استجابة API صريح — ببنية استجابة مستقرة ومتadata ترقيم معرفة (§17).

## النطاق

مثال بنية الاستجابة توضيحي فقط — **عقود API تُصمم وتوافَق عليها بشكل منفصل** (حرفياً §17) — لا نقاط نهاية جديدة (§25/D-36).

## التفاصيل التقنية

### 1) بنية الاستجابة التوضيحية (§17 حرفياً)

```json
{
  "data": [
    {
      "id": "bb-001",
      "name": "Identity",
      "category": "Core Building Block",
      "version": "1.0",
      "provider": {
        "id": "provider-001",
        "name": "Example Provider"
      }
    }
  ],
  "pagination": {
    "page": 1,
    "page_size": 20,
    "total": 100
  }
}
```

### 2) متطلبات الاستجابة الثمانية (§17 حرفياً)

1. **أسماء حقول مستقرة** (Stable Field Names) — لا تغيير صامت يكسر المستهلكين.
2. **قابلية الإفراد الصريحة** (Explicit Nullability) — أي حقل قد يكون فارغاً موثق.
3. **تمثيل تاريخ/وقت متسق** (Consistent Date/Time Representation) — صيغة واحدة عبر كل الاستجابات.
4. **metadata ترقيم معرفة** (Defined Pagination Metadata) — QS-011.
5. **لا حقول داخلية بالخطأ** (No Accidental Internal Fields) — حدود الانتقاء.
6. **لا تسريب بيانات حساسة** — استثناء افتراضي (اتساق §6.3/§12).
7. **استجابات أخطاء متوقعة** — بنية خطأ موحدة لا استثناءات خام.
8. **توافق إصدارات API** (API Versioning Compatibility) — عقود الإسقاطات العامة مُصدَّرة (§6.3).

### 3) سلسلة التحويل

`Read Projection (البنية) → Application DTO (العقد) → API Response (العرض)` — كل حلقة **خريطة صريحة** بلا تمرير كائنات ORM (اتساق نمط Mapper — MAP-001..004 وقيود التسريب REP-005).

## الاعتماديات

- [QS-004](read-model-specification.md) · [QS-005](query-contract-specification.md) · [QS-011](pagination-specification.md).
- [../mapper/entity-mapping-specification.md](../mapper/entity-mapping-specification.md).
- [ADR-10710-006](../../decisions/ADR-10710-006-dto-projection-strategy.md).

## معايير القبول

- AC-07: حدود DTO موثقة (سلسلة التحويل الثلاثية + المتطلبات الثمانية).
- عقود API النهائية خارج نطاق المرحلة — تُعتمد ببواباتها الخاصة (§17 حرفياً).

## المراجع

1. مواصفة المرحلة 10.7.10 (§17).
2. [ADR-10710-006](../../decisions/ADR-10710-006-dto-projection-strategy.md).
