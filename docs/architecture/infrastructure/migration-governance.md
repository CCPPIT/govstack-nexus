# حوكمة Migrations (Migration Governance)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | حوكمة تغييرات مخطط قاعدة البيانات — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.1-DOC-11 |
| **الخرج المرتبط** | ARD-011 — Migration Governance (ADR-1071-010) |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.7.1 — مراجعة معمارية البنية التحتية |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

اعتماد قواعد الحوكمة الثماني ودورة حياة Migration — **حالياً: لا Migrations مصرح بها في هذه المرحلة** (§21: Migrations NOT AUTHORIZED)؛ الحوكمة تحكم 10.7.7 وما بعده.

## النطاق

- **يشمل:** القواعد الثماني، دورة الحياة، معايير الأمان، الوضع القائم.
- **لا يشمل:** توليد أو تشغيل أي Migration في هذه المرحلة.

## التفاصيل التقنية

### 1) القواعد الثماني المعتمدة (§14)

1. كل Schema Change يمر بمراجعة (PR + مراجع معماري).
2. كل Migration قابلة للاختبار على قاعدة اختبار.
3. مراعاة Backward Compatibility (توافق مع الكود المنشر).
4. تحليل Locking Impact (جداول كبيرة = أنماط آمنة).
5. خطة Data Backfill عند الحاجة.
6. لا حذف بيانات دون موافقة صريحة.
7. لا تعديل Migrations مطبقة على بيئات مشتركة دون سياسة صريحة.
8. توثيق Rollback Limitations (بعض العمليات لا تُراجع أمنياً).

### 2) دورة الحياة المعتمدة (§9.1 من خطة 10.7)

```
MODEL CHANGE → GENERATE → REVIEW → TEST → APPLY TO DEVELOPMENT → VALIDATE DATABASE → APPROVE RELEASE
```
مع تقييم الأمان لكل تغيير: Locking Impact · Table Size · Backfill · Rollback Possibility · Backward Compatibility · Deployment Ordering — **migrate ليس آمناً تلقائياً على كل بيئة** (§9.2 حرفياً).

### 3) الوضع القائم (الأدلة)

توجيه الترحيلات عبر MIGRATION_MODULES إلى infrastructure/persistence/migrations (10.5 DOC-02) · ملف واحد منفذ (identity_access.0001_initial) ويعاد التحقق من عدم تغيره في تدقيق هذه المرحلة · لا SQL حساس داخل ملفات Migrations (فحص الأسرار المستودعي يغطيها).

## الاعتماديات

- [../backend/database-connection.md](../backend/database-connection.md) · [data-ownership-model.md](data-ownership-model.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| توثيق Migration Governance | القواعد الثماني + الدورة + معايير الأمان |

## المراجع

1. خطة MVB-PH10.7.1 (§14) وخطة 10.7 (§9).
2. [../../decisions/ADR-1071-010-migration-governance.md](../../decisions/ADR-1071-010-migration-governance.md).
