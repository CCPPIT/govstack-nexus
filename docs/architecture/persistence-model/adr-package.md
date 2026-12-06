# حزمة قرارات نموذج Persistence (Persistence Model ADR Package)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | فهرس حزمة قرارات ADR-1074 — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.4-PM-019 |
| **الخرج المرتبط** | PM-019 — خطوة 10.7.4.12 (مراجعة المعمارية) |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.7.4 — تصميم نموذج Persistence |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

فهرسة قرارات ADR-1074-001..015 الـ 15 — بصيغة موحدة تغطي **العناصر الستة المطلوبة حرفياً** (السياق · البدائل · القرار · العواقب · الأثر الأمني · حالة الاعتماد) بأقسام السلسلة التسعة الموحدة (إضافة بيان المشكلة/محددات القرار/الأثر الأدائي) — جميعها Proposed.

## النطاق

- **يشمل:** الجدول الخمس عشري + الإسناد الثنائي.
- **لا يشمل:** اعتماداً — Approval Status: Proposed — Pending Approval.

## التفاصيل التقنية

### 1) جدول القرارات الـ 15 (§23)

| ADR | القرار | الوثيقة التفصيلية |
|---|---|---|
| ADR-1074-001 | ترجمة التجمعات إلى الجداول | aggregate-persistence-mapping |
| ADR-1074-002 | استراتيجية تخزين الكيانات | entity-persistence-specification |
| ADR-1074-003 | استراتيجية تخزين كائنات القيمة | value-object-persistence-specification |
| ADR-1074-004 | ملكية بيانات السياقات | data-ownership-matrix |
| ADR-1074-005 | تنظيم المخطط الفيزيائي | physical-erd |
| ADR-1074-006 | استراتيجية المفتاح الأساسي | primary-foreign-key-strategy |
| ADR-1074-007 | استراتيجية المفاتيح الأجنبية | primary-foreign-key-strategy |
| ADR-1074-008 | استراتيجية الحذف والاحتفاظ | retention-deletion-specification |
| ADR-1074-009 | استراتيجية بيانات التدقيق | audit-lifecycle-specification |
| ADR-1074-010 | استراتيجية التفرد الأعمال | constraints-specification |
| ADR-1074-011 | استراتيجية الفهرسة | index-design-specification |
| ADR-1074-012 | سياسة استخدام JSONB | jsonb-usage-specification |
| ADR-1074-013 | التزامن والإصدارات | concurrency-versioning-specification |
| ADR-1074-014 | تخزين أحداث المجال | logical-erd (§19 — Transactional Outbox عند المتطلب — D-20) |
| ADR-1074-015 | تخزين بيانات ملفات الملفات | (§20 — ملفات خارجية، بيانات ميتا فقط) |

### 2) الإسناد والاتساق

كل ADR يشير إلى وثيقته وكل وثيقة PM تشير إلى قراراتها — الإسناد مفحوص آلياً؛ الاتساق مع ADR-1071/1072/1073 موثق داخل كل ADR — لا تعارض.

## الاعتماديات

- ملفات ADR-1074-001..015 في docs/decisions/.
- [../../repository/repository-decisions.md](../../repository/repository-decisions.md) — C-17/D-30.

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| مراجعة ADRs المطلوبة | الفهرس الكامل الـ 15 (AC-19 §25) |

## المراجع

1. خطة MVB-PH10.7.4 (§23).
2. [persistence-model-validation-report.md](persistence-model-validation-report.md) — PM-020.
