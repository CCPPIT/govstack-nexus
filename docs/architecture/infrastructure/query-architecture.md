# معمارية الاستعلامات (Query Architecture)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية قراءة البيانات وQuery Services — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.1-DOC-10 |
| **الخرج المرتبط** | ARD-010 — Query Services Strategy (ADR-1071-009) |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.7.1 — مراجعة معمارية البنية التحتية |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

اعتماد الفصل بين عمليات الأوامر والاستعلامات ومسار القراءة المحسّن — **بلا Distributed CQRS ولا فصل قواعد بيانات** (§13 صريح — متسق مع D-21).

## النطاق

- **يشمل:** المسارين، معايير Query Services، القواعد الأربع.
- **لا يشمل:** تنفيذ Query Services (10.7.10).

## التفاصيل التقنية

### 1) المساران المعتمدان (§13)

```
أوامر (كتابة): Application Command → Domain Aggregate → Repository → Database
استعلامات (قراءة): Application Query → Query Service → Optimized ORM Query → Read DTO
```

### 2) متى تُنشأ Query Service

القراءات التي تحتاج: Filtering · Pagination · Sorting · Aggregation · Reporting · Search · Optimized Projections — دون تحميل Aggregate كامل (الانسجام مع DOC-06: لا تضخيم المستودعات).

### 3) القواعد الأربع المعتمدة (10.7 §12)

1. Query Services لا تعدل Domain State إطلاقاً.
2. لا تعيد ORM Models مباشرة إلى API — Read DTOs حصراً.
3. لا خلط Query Optimization مع Domain Rules (التحسين في طبقة القراءة).
4. **قياس الأداء قبل** إضافة Caching أو تحسينات معقدة (يرتبط بقرار Caching المؤجل — DOC-15 لاحقاً في 10.7.13).

## الاعتماديات

- [repository-strategy.md](repository-strategy.md) · [../domain/command-query-contracts.md](../domain/command-query-contracts.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| اعتماد Query Services Strategy | المساران + المعايير + القواعد الأربع |

## المراجع

1. خطة MVB-PH10.7.1 (§13) وخطة 10.7 (§12).
2. [../../decisions/ADR-1071-009-query-services.md](../../decisions/ADR-1071-009-query-services.md).
