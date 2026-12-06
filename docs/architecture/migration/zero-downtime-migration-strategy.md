| **عنوان الوثيقة** | استراتيجية الترحيل بصفر توقف (Zero-Downtime Migration Strategy) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.7-MIG-012 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.7 |

## الغرض

تثبيت متطلبات هندسة تحديثات Schema مع تقليل توقف الخدمة — التوافق الثنائي والفهرسة الآمنة والتنسيق والمراقبة.

## النطاق

- **يشمل:** المتطلبات الثمانية · اعتبارات PostgreSQL السبعة · قاعدة مراجعة SQL الخاص.
- **لا يشمل:** تنفيذ الآن (§24) · تكافل الإصدارات التفصيلي (PG-003).

## التفاصيل التقنية

### 1) المتطلبات الثمانية

**Backward Compatibility** (النسخة القائمة تعمل مع Schema الجديد) · **Forward Compatibility عند الحاجة** · **Expand–Migrate–Contract** (MIG-011) · **Application Version Compatibility** · **Safe Index Creation** · **Background Data Backfills** (خارج مسار الطلب) · **Deployment Coordination** · **Monitoring During Migration** (MIG-018).

### 2) اعتبارات PostgreSQL السبعة

تقييم: **Table Locks** · **Long-running Transactions** · **Index Creation Strategy** · **Constraint Validation** · **Table Rewrite Operations** · **Write Availability** · **Replication Lag إن وجدت** (حرفياً §10.2).

### 3) الفهرسة الآمنة ومراجعة SQL الخاص

قد يتطلب إنشاء الفهارس الكبيرة **CREATE INDEX CONCURRENTLY** بمراعاة قيود PostgreSQL وطريقة إدارة Django لهذه العمليات (Atomic غير متاح داخلها — تعامل موثق وقت التفعيل)؛ **لا يجوز استخدام أساليب تنفيذ خاصة بقاعدة البيانات دون مراجعة SQL الناتج واختبارها** (حرفياً — sqlmigrate إلزامي + اختبار PostgreSQL C-15)؛ الفهارس المعيارية تلتزم ORM-008.

## الاعتماديات

- [ORM-008](../orm/indexing-standard.md) — معيار الفهرسة المعتمد.
- [PG-008](../postgresql/migration-governance.md) — حوكمة PostgreSQL القائمة.
- ADR-1077-011 · ADR-1077-005.

## معايير القبول

- AC-12: متطلبات الصفر-توقف موثقة (الثمانية + اعتبارات PG).
- AC-22: لا تنفيذ فهرسة/SQL خاص الآن (§24).

## المراجع

1. خطة MVB-PH10.7.7 (§10 الصفر-توقف).
2. [MIG-013](migration-risk-assessment.md) — أقفال الجداول ترفع الخطر.
3. [MIG-017](migration-testing-plan.md) — اختبار على PostgreSQL الفعلي.
