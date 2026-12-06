| **عنوان الوثيقة** | مواصفة ترجمة أخطاء Persistence (Error Translation) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.6-REP-013 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.6 |

## الغرض

تثبيت أن **أخطاء Django ORM الخام لا تصل إلى المجال أو واجهات API** — سلّم ترجمة معنون بأدلة تشخيصية آمنة.

## النطاق

- **يشمل:** جدول الترجمة الخمسي · حجب التفاصيل الداخلية · القناة التشخيصية الآمنة.
- **لا يشمل:** فئات فشل الترجمة المجالية (MAP-014) · امتداد شجرة NexusError الفعلي (عند أول مستهلك — ADR-1075-013).

## التفاصيل التقنية

### 1) جدول الترجمة الخمسي

| خطأ Persistence | المعنى الآمن للتطبيق |
|---|---|
| `DoesNotExist` | Resource Not Found |
| `MultipleObjectsReturned` | Data Integrity / Query Contract Violation |
| `IntegrityError` | Persistence Constraint Violation |
| `OperationalError` | Database Availability Failure |
| `DatabaseError` | Persistence Operation Failure |

### 2) حجب التفاصيل الداخلية

**عدم كشف SQL أو Database Credentials أو Internal Stack Traces للمستخدم النهائي** (حرفياً) — امتداد المغلف القائم (422≠500) وحجب 10.5 (DOC-09)؛ المرجع القائم يمنع حتى وصول `DoesNotExist` (يرفع `UserNotFoundError` مجالياً — REP-003 §2).

### 3) القناة التشخيصية الآمنة

**الحفاظ على تفاصيل تشخيصية داخلية آمنة عبر Logging وObservability** — سياق آمن بلا حساسيات (MAP-014)؛ **لا معاملة كل أخطاء Persistence على أنها Not Found** (anti-pattern §18)؛ التفريق فشل ترجمة (مجالي) عن فشل persistence (بنية) مفترق حرفياً (ADR-1075-013).

## الاعتماديات

- [DOC-09](../infrastructure/security-standards.md) — معايير الأمن والحجب.
- [MAP-014](../mapper/mapping-error-handling-standard.md) — فئات أخطاء الترجمة السبع.
- ADR-1076-012 · ADR-1075-013.

## معايير القبول

- AC-13: استراتيجية الترجمة موثقة (الجدول الخمسي + الحجب + التشخيص).
- AC-16: استجابات خطأ آمنة بلا تسريب داخلي.

## المراجع

1. خطة MVB-PH10.7.6 (§13 ترجمة الأخطاء).
2. [repository-decisions](../repository/repository-decisions.md) — D-32.
3. المرجع: `shared/exceptions/base.py` (NotFoundError ورفيعها) + `user_repository_errors.py`.
