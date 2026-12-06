| **عنوان الوثيقة** | خطة اختبار الترحيل (Migration Testing Plan) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.7-MIG-017 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.7 |

## الغرض

تثبيت الاختبارات الإثنتا عشرة المطلوبة ومصفوفة الاختبار السباعية والتحقق على PostgreSQL الفعلي — فلا ترحيلة معتمدة بلا اختبار.

## النطاق

- **يشمل:** الاختبارات الإثنتا عشرة · المصفوفة السباعية · قاعدة PostgreSQL.
- **لا يشمل:** تنفيذ اختبارات ترحيل الآن (لا ترحيلات جديدة §24) · بيئة PG فعلية (C-15 عند توفره).

## التفاصيل التقنية

### 1) الاختبارات الإثنتا عشرة

Migration Generation Validation · Migration Graph Validation · Clean Database Migration · Existing Database Upgrade · Forward Migration Test · Reverse Migration Test عند إمكانية ذلك · Data Integrity Validation · Constraint Validation · Index Validation · Application Compatibility Test · Performance Test · Failure Recovery Test.

### 2) المصفوفة السباعية

| الاختبار | النتيجة المتوقعة |
|---|---|
| Fresh Database Setup | إنشاء Schema صحيح |
| Upgrade from Previous Version | ترقية دون فقد بيانات |
| Data Migration | تحويل البيانات وفق القواعد |
| Reverse Migration | استعادة الحالة السابقة عند دعم ذلك |
| Constraint Validation | رفض البيانات غير الصالحة |
| Dependency Validation | عدم وجود تعارضات |
| Application Compatibility | التطبيق يعمل مع Schema المعتمدة |

### 3) قاعدة PostgreSQL

**اختبارات التكامل المهمة على PostgreSQL الفعلي** خصوصاً عندما تعتمد الترحيلة على **JSONB** · **PostgreSQL Constraints** · **Index Types** · **Locking Behavior** · **Database-specific SQL** (حرفياً §15.3) — لا SQLite بديلاً مكافئاً لاختبار خصائص PostgreSQL (اتساق C-15/REP-017).

## الاعتماديات

- [ORM-014](../orm/persistence-testing-standard.md) — اختبار Persistence القائم.
- [MIG-015](environment-execution-strategy.md) — بيئات التشغيل.
- ADR-1077-015 · ADR-1077-018.

## معايير القبول

- AC-17: استراتيجية الاختبار مكتملة (الاثنتا عشرة + المصفوفة + PG).
- AC-22: المرجع 0001_initial مفحوص ضمن pytest 22 القائمة — لا اختبارات ترحيل جديدة (§24).

## المراجع

1. خطة MVB-PH10.7.7 (§15 استراتيجية الاختبار).
2. [MIG-009](reversible-migration-policy.md) — شرط اختبار العكس.
3. [repository-decisions](../repository/repository-decisions.md) — C-15 · D-33.
