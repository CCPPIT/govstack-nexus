# سجل قرارات ADR (ADR Registry)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | السجل المركزي لقرارات المرحلة 10.7.1 — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.1-DOC-15 |
| **الخرج المرتبط** | ARD-015 — ADR Registry |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.7.1 — مراجعة معمارية البنية التحتية |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

الفهرسة المركزية لقرارات ADR-1071-001..011، وتوثيق **سابقة السلسلتين** في سجل القرارات (ADR/adr) وجدولة الدمج.

## النطاق

- **يشمل:** جدول القرارات الـ 11، سابقة السلسلتين، قواعد الإسناد.
- **لا يشمل:** تعديل قرارات سابقة مقفلة.

## التفاصيل التقنية

### 1) جدول قرارات ADR-1071 (Proposed حتى اعتماد Baseline)

| ADR | الموضوع | الوثيقة المرتبطة |
|---|---|---|
| ADR-1071-001 | نمط البنية التحتية (Modular Monolith + DDD + Clean) | infrastructure-architecture-review |
| ADR-1071-002 | نموذج ملكية البيانات (قاعدة واحدة + بادئات وحدات) | data-ownership-model |
| ADR-1071-003 | PostgreSQL قاعدة وحيدة + قرارات النشر | postgresql-architecture-decision |
| ADR-1071-004 | عزل Django ORM عن المجال | django-orm-isolation |
| ADR-1071-005 | استراتيجية المستودعات | repository-strategy |
| ADR-1071-006 | استراتيجية الـ Mapping | domain-mapping-strategy |
| ADR-1071-007 | إدارة المعاملات | transaction-strategy |
| ADR-1071-008 | Unit of Work = Option A | unit-of-work-decision |
| ADR-1071-009 | Query Services | query-architecture |
| ADR-1071-010 | حوكمة Migrations | migration-governance |
| ADR-1071-011 | Adapters الخارجية | external-adapter-architecture |

### 2) سابقة السلسلتين في docs/decisions/

المستودع يضم سلسلتين نشأتين قبل توحيد التسمية: ADR-0001..0005 (قرارات المراحل 10/10.2 — الجدول الكبير) وadr-0001..0012 (قرارات مساندة بالأحرف الصغيرة). **السابقة الموثقة**: كلا النمطين مقبول تاريخياً؛ تسلسل القرارات الجديدة منذ 10.7.1 يعتمد الصيغة الموحدة `ADR-<phase>-<seq>` (ADR-1071-xxx). الدمج الآلي للسلسلتين مؤجل (لا قيمة فورية ولا تغيير ملفات مقفلة) — يوثق في هذه الوثيقة كدين مبدأ التوحيد.

### 3) قواعد الإسناد

كل ADR-1071 يعبر عن القرار في أقسامه الثمانية ويشير إلى وثيقته التفصيلية؛ كل وثيقة DOC تشير إلى ADR المقابل — الإسناد ثنائي الاتجاه وفحصه آلي.

## الاعتماديات

- [../../decisions/ADR-1071-001-infrastructure-style.md](../../decisions/ADR-1071-001-infrastructure-style.md) — رأس سلسلة ADR-1071 (11 ملفاً).
- [../../decisions/ADR-1071-003-postgresql-deployment.md](../../decisions/ADR-1071-003-postgresql-deployment.md) — مثال الإسناد الثنائي.
- [../../repository/repository-decisions.md](../../repository/repository-decisions.md) — سجل C/D.

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| توثيق القرارات بـ ADRs | الجدول + سابقة السلسلتين + قواعد الإسناد |

## المراجع

1. خطة MVB-PH10.7.1 (§18).
2. [../../validation/phase-10.7.1-validation-report.md](../../validation/phase-10.7.1-validation-report.md).
