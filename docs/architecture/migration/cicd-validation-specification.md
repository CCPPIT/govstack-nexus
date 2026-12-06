| **عنوان الوثيقة** | مواصفة تحقق الترحيل في CI/CD (CI/CD Migration Validation) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.7-MIG-020 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.7 |

## الغرض

تثبيت دمج تحقق الترحيلات ضمن CI Pipeline — سلسلة التحقق الثمانية والأدوات الدراسية الخمسة — مع بقاء تنفيذ الإنتاج منفصلاً ومصرحاً.

## النطاق

- **يشمل:** سلسلة CI الثمانية · الأدوات الخمسة · قاعدة الفصل عن الإنتاج.
- **لا يشمل:** إعداد CI/CD فعلي (حظر §24 حرفياً) — التصميم للسير المستقبلي.

## التفاصيل التقنية

### 1) سلسلة CI الثمانية

Pull Request → Static Checks → Migration Consistency Check → Migration Graph Check → Build Test Database → Apply Migrations → Run Integration Tests → Migration Review Result → Merge Approval — التحقق آلي على بيئة الاختبار (MIG-015) لا الإنتاج.

### 2) الأدوات الخمسة

**Django System Checks** · **makemigrations --check** (كشف Models بلا ترحيلة — بوابة دمج) · **migrate --plan** (عرض الخطة) · **Automated Migration Tests** (مصفوفة MIG-017) · **SQL Review** (sqlmigrate ضمن PR) · **CI Approval Gates** — بوابة الدمج لا تلغي بوابة الاعتماد البشري (MIG-014).

### 3) قاعدة الفصل

**تنفيذ ترحيل Production عملية منفصلة ومصرحاً بها** (حرفياً §18) — CI يتحقق ولا ينشر للإنتاج؛ التنفيذ عبر المُنفذ المصرح حصراً (MIG-016).

## الاعتماديات

- [MIG-017](migration-testing-plan.md) — الاختبارات الآلية.
- [MIG-006](dependency-governance.md) — فحص الرسم البياني في CI.
- ADR-1077-018 · ADR-1077-013.

## معايير القبول

- AC-20: استراتيجية تحقق CI/CD محددة (السلسلة + الأدوات).
- AC-22: لا إعداد CI/CD فعلي الآن (§24).

## المراجع

1. خطة MVB-PH10.7.7 (§18 الأتمتة وCI/CD).
2. [MIG-016](production-migration-governance.md) — الفصل عن الإنتاج.
3. [repository-decisions](../repository/repository-decisions.md) — D-33.
