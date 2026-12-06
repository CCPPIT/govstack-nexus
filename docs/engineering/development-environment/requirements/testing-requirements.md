# متطلبات الاختبار (Testing Requirements)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | متطلبات الاختبار |
| **معرف الوثيقة** | MVB-PH11.1.1-DERA-011 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.1 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

تحديد المتطلبات الاختبارية الاثني عشر (§13 — TR-001..012) — **"يجب أن تكون الاختبارات قابلة للتشغيل بصورة مستقلة عن Production"** (حرفياً).

## النطاق

الجدول الاثناعشري بحالته الفعلية — بلا اختبارات أو أطر جديدة (§26 حرفياً) — المجلدات المعلنة وفق عرفها (لا توصف "مفقودة").

## التفاصيل التقنية

### المتطلبات الاختبارية (§13 حرفياً — TR-001..012)

| المعرف | المتطلب الحرفي | الحالة الفعلية |
|---|---|---|
| TR-001 | Domain Unit Tests | ✓ حي — tests/unit/domain (نقاء المجال مدقق) |
| TR-002 | Application Unit Tests | ✓ حي — tests/unit/application (register_user) |
| TR-003 | Infrastructure Integration Tests | **معلن هيكلياً — بلا اختبارات بعد** — يحتاج قرار PostgreSQL بCI (سابقة ADR-10715-005) |
| TR-004 | Repository Tests | ضمن وحدات البنية — اختبارات مستقبلية بقرار |
| TR-005 | API Tests | ✓ حي — tests/unit/api (observability) |
| TR-006 | Frontend Component Tests | ✓ حي — vitest (7+6+9 = 22) |
| TR-007 | End-to-End Tests | tests/e2e معلن هيكلياً — بلا إطار معتمد (فجوة DERA-004) |
| TR-008 | Database Tests | ✓ عبر SQLite :memory: (عزل كلي) — توسعة تكاملية بقرار |
| TR-009 | Architecture Boundary Tests | ✓ حي — اختبارا المعمارية + فاحص طبقات (صفر مخالفات) |
| TR-010 | Security Tests | tests/security معلن هيكلياً — فجوة مستقبلية |
| TR-011 | Performance Tests | tests/performance معلن هيكلياً — فجوة مستقبلية |
| TR-012 | Regression Tests | الحزمة الحية (44 اختباراً) تنفذ دور الانحدار — التوسعة بقرار |

### قاعدة الاستقلال

**"قابلة للتشغيل بصورة مستقلة عن Production"** — والتحقق الحي: صفر شبكة وصفر قاعدة إنتاج بالحزمة (SQLite :memory: · MD5 · EAGER) — 22 passed فعلياً داخل محقق المرحلة.

## الاعتماديات

[بيئة الاختبار DEV-DEL-009](../../devops/testing-environment-specification.md) · [ADR-1111 بيئة الاختبار](../../../decisions/ADR-1111-testing-environment.md) · [DERA-012 الجودة](code-quality-requirements.md).

## معايير القبول

- **AC-11**: تحديد Testing Requirements — الجدول الاثناعشري بحالته الفعلية أعلاه.
- المجلدات المعلنة الخمسة (e2e · interoperability · security · performance · acceptance) كما هي بلا اختبارات جديدة (§26 حرفياً).

## المراجع

1. [DERS الوثيقة الأم](ders-development-environment-requirements.md).
2. [DERA-004 متطلبات الواجهة](frontend-requirements.md) (TR-006/007).
