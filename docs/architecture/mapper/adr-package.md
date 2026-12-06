# حزمة قرارات Mapper (Mapper ADR Package)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | فهرس حزمة قرارات ADR-1075 — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.5-MAP-017 |
| **الخرج المرتبط** | MAP-017 — مراجعة القرارات |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.7.5 — هندسة Mapper بين المجال والتخزين |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

فهرسة قرارات ADR-1075-001..015 الـ 15 — بأقسام السلسلة الموحدة التسعة (تغطي العناصر السبعة المطلوبة حرفياً: السياق · بيان المشكلة · البدائل · القرار المقترح · العواقب · الأثر الأمني · الأثر الأدائي · حالة الاعتماد) — جميعها Proposed.

## النطاق

- **يشمل:** الجدول الخمس عشري + الإسناد الثنائي.
- **لا يشمل:** اعتماداً — Approval Status: Proposed — Pending Approval.

## التفاصيل التقنية

### 1) جدول القرارات الـ 15 (§22)

| ADR | القرار | الوثيقة التفصيلية |
|---|---|---|
| ADR-1075-001 | الموضع المعماري للـ Mapper | mapper-architecture-specification |
| ADR-1075-002 | استراتيجية اتجاهات الترجمة | domain-to-persistence-mapping-standard |
| ADR-1075-003 | استراتيجية ترجمة الكيانات | entity-mapping-specification |
| ADR-1075-004 | استراتيجية ترجمة كائنات القيمة | value-object-mapping-specification |
| ADR-1075-005 | استراتيجية إعادة بناء التجمعات | aggregate-reconstruction-specification |
| ADR-1075-006 | استراتيجية ترجمة العلاقات | relationship-mapping-specification |
| ADR-1075-007 | استراتيجية ترجمة المعرّفات | identifier-mapping-specification |
| ADR-1075-008 | ترجمة التعدادات والحالة | enum-state-mapping-specification |
| ADR-1075-009 | ترجمة القابلية للفراغ | nullability-mapping-specification |
| ADR-1075-010 | ترجمة الزمن والنقود | date-time-money-mapping-specification |
| ADR-1075-011 | معالجة حالة الـ Persistence | persistence-state-handling-specification |
| ADR-1075-012 | ترجمة نماذج القراءة | read-model-mapping-specification |
| ADR-1075-013 | استراتيجية أخطاء الترجمة | mapping-error-handling-standard |
| ADR-1075-014 | معايير أداء الترجمة | mapping-performance-standard |
| ADR-1075-015 | استراتيجية اختبار Mapper | mapper-testing-specification |

### 2) الإسناد والاتساق

كل ADR يشير إلى وثيقته وكل وثيقة MAP تشير إلى قراراتها — مفحوص آلياً؛ الاتساق مع السلاسل السابقة (ADR-1071..1074) موثق داخل كل ADR — لا تعارض.

## الاعتماديات

- ملفات ADR-1075-001..015 في docs/decisions/.
- [../../repository/repository-decisions.md](../../repository/repository-decisions.md) — C-18/D-31.

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| مراجعة ADRs المطلوبة | الفهرس الكامل الـ 15 (AC-20 §24) |

## المراجع

1. خطة MVB-PH10.7.5 (§22).
2. [mapping-validation-report.md](mapping-validation-report.md) — MAP-018.
