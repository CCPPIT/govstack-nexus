| **عنوان الوثيقة** | سير مراجعة واعتماد الترحيل (Migration Review Workflow) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.7-MIG-014 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.7 |

## الغرض

اعتماد سير موحد للمراجعة من تغيير النموذج حتى التحقق بعد الترحيل — بلا تجاوز مراحل لمجرد التوليد الآلي.

## النطاق

- **يشمل:** المراحل الإثنتا عشرة · قاعدة عدم التجاوز · فصل التوليد عن الاعتماد.
- **لا يشمل:** التنفيذ الفعلي (§24) · حوكمة الإنتاج (MIG-016).

## التفاصيل التقنية

### 1) المراحل الإثنتا عشرة

MODEL CHANGE → GENERATE MIGRATION → REVIEW MIGRATION FILE → **INSPECT GENERATED SQL** (sqlmigrate) → RUN AUTOMATED CHECKS (system checks + makemigrations --check) → TEST ON DEVELOPMENT DATABASE → TEST ON CLEAN DATABASE → TEST UPGRADE / REVERSE WHERE POSSIBLE → ENGINEERING APPROVAL → ENVIRONMENT-SPECIFIC APPROVAL → **AUTHORIZED EXECUTION** → POST-MIGRATION VALIDATION.

### 2) قاعدة عدم التجاوز

**لا تجاوز مراحل المراجعة والاختبار لمجرد أن الترحيلة تولدت آلياً بواسطة Django** (حرفياً §12) — التوليد الآلي يضمن الاتساق مع Models لا صحة القرار الهندسي؛ فحص MIG-013 يحدد عمق المراجعة في كل مرحلة.

### 3) فصل التوليد عن الاعتماد

امتداد القاعدة المعمارية MIG-001 (أنشطة منفصلة): مولّد الترحيلة (Developer) غير معتمدها (Engineering Approval) ومنفذها (Authorized Operator — MIG-016) — الأدوار التنظيمية المفصولة §14.1.

## الاعتماديات

- [MIG-002](django-migration-standards.md) — أدوات المراجعة.
- [MIG-013](migration-risk-assessment.md) — عمق المراجعة حسب الفئة.
- ADR-1077-013 · ADR-1077-014.

## معايير القبول

- AC-14: سير المراجعة مكتمل (المراحل + قاعدة عدم التجاوز).
- AC-23: الموافقة الصريحة شرط تنفيذ (بوابة §25).

## المراجع

1. خطة MVB-PH10.7.7 (§12 سير المراجعة · §14.1 الأدوار).
2. [MIG-016](production-migration-governance.md) — التنفيذ المصرح.
3. [repository-decisions](../repository/repository-decisions.md) — D-33.
