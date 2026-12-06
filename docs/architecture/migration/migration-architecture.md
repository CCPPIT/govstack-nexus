| **عنوان الوثيقة** | معمارية ترحيلات قاعدة البيانات (Database Migration Architecture) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.7-MIG-001 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.7 |

## الغرض

تثبيت استراتيجية مؤسسية لإدارة تطور Database Schema عبر Django Migrations وPostgreSQL — تطور منظم وآمن وقابل للتتبع مع سلامة البيانات والتوافق بين إصدارات التطبيق.

## النطاق

- **يشمل:** تعريف الترحيلة · سلسلة الأنشطة السباعية · القاعدة المعمارية الحاكمة · المبادئ الحوكمية.
- **لا يشمل:** إنشاء ملفات ترحيل فعلية أو تطبيقها (§24 — D-33) · تغيير إعدادات قاعدة البيانات.

## التفاصيل التقنية

### 1) تعريف الترحيلة

Database Migration **تغيير موثق ومُرقّم** على بنية قاعدة البيانات أو بياناتها يمكن بتتبع تطور Schema مع تطور التطبيق — أنماطه: إنشاء Table · إضافة/تعديل Column · إنشاء Index · إضافة Foreign Key · تعديل Constraint · إعادة تنظيم البيانات · نقل البيانات بين جداول · إزالة Column بعد التأكد من عدم استخدامه — وفي Django تمثيلها بـ Migration Files.

### 2) سلسلة الأنشطة السباعية

DOMAIN DESIGN (Entities/Aggregates) → ORM MODEL DESIGN (Django Models) → MIGRATION GENERATION (makemigrations) → MIGRATION REVIEW (Dependency/Safety/SQL) → MIGRATION VALIDATION (Tests/Dry Run/Checks) → APPROVED EXECUTION (migrate) → POSTGRESQL (Schema/Data/Constraints).

### 3) القاعدة المعمارية الحاكمة

**توليد الترحيل ومراجعته واعتماده وتنفيذه أنشطة منفصلة** (حرفياً §2) — لا نشاط يختصم آخر؛ التوليد الآلي لا يعفي من المراجعة (MIG-014).

### 4) المبادئ الحوكمية الإحدى عشرة

كل ترحيلة: **Version Controlled** (ضمن Git) · **Traceable** (سبب واضح) · **Reviewable** (قابلة للمراجعة قبل التنفيذ) · **Consistent** (لا تغييرات Schema غير موثقة) · **Testable** (تُختبر قبل الاعتماد) · **Reproducible** (إعادة بناء Schema من تاريخ الترحيلات) · **Safe** (تقييم مخاطر القفل وفقدان البيانات) · **Auditable** (تسجيل عمليات التنفيذ) · **Controlled** (لا تطبيق دون موافقة مناسبة) · **Compatible** (تقييم توافق التطبيق مع Schema الجديد والقديم عند الحاجة) — إطاراً يتكامل مع الحوكمة القائمة PG-008.

## الاعتماديات

- [PG-008](../postgresql/migration-governance.md) — حوكمة الترحيل على مستوى PostgreSQL.
- [ORM-001](../orm/structural-position-standard.md) — الموضع البنيوي للنماذج المولدة منها الترحيلات.
- ADR-1077-001 · ADR-1077-005.

## معايير القبول

- AC-01: معمارية الترحيل موثقة (التعريف + السلسلة + القاعدة + المبادئ).
- AC-22: لا ملفات ترحيل جديدة غير معتمدة (§24 مثبت بالفحص — D-33).

## المراجع

1. خطة MVB-PH10.7.7 (§1 الهدف · §2 المعمارية · §3 المبادئ).
2. [repository-decisions](../repository/repository-decisions.md) — C-20 · D-33.
3. المرجع: `identity_access/infrastructure/persistence/migrations/0001_initial.py`.
