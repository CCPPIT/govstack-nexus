| **عنوان الوثيقة** | استراتيجية اختبار المستودعات (Repository Testing Strategy) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.6-REP-017 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.6 |

## الغرض

تثبيت فئات اختبار المستودعات الخمس والتحقق على PostgreSQL — بحيث يثبت كل تنفيذ حق عقدّه وسلامة معاملاته وحدوده المعمارية.

## النطاق

- **يشمل:** الفئات الخمس · سيناريوهات التكامل الثمانية · قاعدة PostgreSQL.
- **لا يشمل:** اختبارات مستودعات جديدة (لا مستودعات جديدة §23) · بيئة PG فعلية (C-15 عند توفره).

## التفاصيل التقنية

### 1) الفئات الخمس

**Contract Tests** — كل تنفيذ يحقق العقد المتفق عليه · **Integration Tests** بالسيناريوهات الثمانية (Save New · Retrieve Existing · Update · Remove وفق السياسة · Missing · Duplicate Identifier · Constraint Violation · **Mapping Reconstruction**) · **Transaction Tests** (Commit Success · Rollback Failure · Partial Failure · Nested عند الحاجة) · **اختبارات التزامن** (Concurrent Updates · Optimistic Conflict · Locking Behavior · Lost Update Prevention) · **Architecture Tests** (المجال بلا Django · التطبيق بلا تنفيذات Infrastructure مباشرة · Infrastructure ينفذ العقود · لا Cross-Context ORM · لا تسريب QuerySets).

### 2) قاعدة PostgreSQL

**اختبارات التكامل المهمة تنفذ على PostgreSQL ولا يعد SQLite بديلاً مكافئاً لاختبار خصائص PostgreSQL** (حرفياً) — المسار التكاملي C-15 عند توفر البيئة؛ حتى ذلك الحين يبقى المرجع مفحوصاً بمحرك الاختبار القائم بشفافية موثقة.

### 3) الوضع المرجعي والتفعيل

22 اختباراً قائمة تغطي المستودع المرجعي (عقده · عدم وجوده · تفرد بريده)؛ فحوص المعمارية مفروضة قائمة (validate-backend-layers + boundaries)؛ **الفئات الخمس كاملة تتفعل لكل مستودع جديد عند تفعيله** (D-32 — ADR-1076-014) مع اختبارات عدد الاستعلامات (REP-007).

## الاعتماديات

- [MAP-016](../mapper/mapper-testing-specification.md) — اختبارات Mapper (دائرية/معمارية).
- [ORM-014](../orm/persistence-testing-standard.md) — اختبار Persistence.
- ADR-1076-014 · C-15 · D-32.

## معايير القبول

- AC-17: استراتيجية الاختبار مكتملة (الفئات الخمس + PG).
- AC-18: حدود المعمارية قابلة للاختبار ومفروضة قائمة.

## المراجع

1. خطة MVB-PH10.7.6 (§17 استراتيجية الاختبار).
2. [repository-decisions](../repository/repository-decisions.md) — C-15 · D-32.
3. المرجع: `apps/backend` اختبارات المستودعات القائمة (22).
