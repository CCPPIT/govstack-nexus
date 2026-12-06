# مواصفة استراتيجية اتصال قاعدة البيانات (Database Connection Strategy)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة استراتيجية اتصال PostgreSQL — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.5-DOC-07 |
| **الخرج المرتبط** | BE-007 — Database Connection Strategy |
| **الإصدار / الحالة** | 1.0 — Proposed (منفذة) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.5 — هندسة أساس الـ Backend |

## الغرض

توثيق نطاق المرحلة العشرة (§10): استراتيجية الاتصال، الفصل البيئي، الترحيلات، المعاملات، فحص الصحة، ومتطلبات النسخ والأمن — **دون إنشاء Business Models أو جداول Domain** (تصميم ERD مؤجل لموضوعه).

## النطاق

- **يشمل:** الاتصال حسب البيئة، migrations، transactions، health، Backup/Security principles.
- **لا يشمل:** ERD ونماذج المجال المستقبلية.

## التفاصيل التقنية

### 1) مصفوفة الاتصال حسب البيئة (منفذة)

| البيئة | المشغل | المصدر | ملاحظات |
|---|---|---|---|
| development | postgresql | البيئة بافتراضات محلية موثقة | localhost:5432 |
| testing | sqlite3 :memory: | ثابتة | سرعة وعزل كامل |
| production | postgresql | **البيئة إلزامياً (fail-fast)** | CONN_MAX_AGE=60 لإعادة استخدام الاتصالات |
| Docker Compose | postgres:16-alpine | healthcheck-gated | ينتظر جاهزية القاعدة قبل الإقلاع |

### 2) استراتيجية الترحيلات (Migration Strategy)

`MIGRATION_MODULES` يعيد توجيه ترحيلات كل وحدة إلى `infrastructure/persistence/migrations` — لا ملفات migration في طبقات Domain/Application؛ الترحيل إنشاء بنية تحتي محض. التنفيذ المرجعي: identity_access 0001_initial.

### 3) إدارة المعاملات (Transaction Management)

حدود المعاملات **صريحة في Application Layer** (المنسق يحدد وحدة الذرية) — لا معاملات عشوائية في Views؛ Django atomic_tenant فكرة مستقبلية عند أول وحدة معقدة — اليوم: الذرية عبر استخدامات select_for_update/atomic موثقة عند الحاجة.

### 4) فحص صحة القاعدة والاتصال

نقطة `api/health/` تفحص الاتصال فعلياً (`SELECT 1`) وتعيد حالة "ok"/"unavailable" **بدون أي تفاصيل داخلية** (§16 أمان الفحص) — 503 عند تعذر القاعدة ليصم الحاوية unhealthy.

### 5) Backup & Recovery Requirements (متطلبات موثقة — تنفيذها لاحقاً)

قاعدة الالتزام: نسخ يومية كاملة + WAL مستمر عند النشر، اختبار استرجاع دوري موثق، RPO/RTO يحددان في مرحلة النشر — **متطلبات مرحلة النشر لا تنفذ في 10.5**.

### 6) مبادئ أمن القاعدة

مستخدم تطبيق بأقل صلاحية (لا superuser)، كلمة المرور من البيئة حصراً، تشفير الاتصال عند النشر (TLS)، لا وصول مباشر للتطوير على قاعدة الإنتاج.

## الاعتماديات

- [django-configuration.md](django-configuration.md) · [health-checks.md](health-checks.md).
- [../../../infrastructure/docker/docker-compose.yml](../../../infrastructure/docker/docker-compose.yml) — PostgreSQL الحاوياتية.

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| اعتماد Database Connection Strategy | المصفوفة + الترحيلات + المعاملات + المتطلبات الموثقة |

## المراجع

1. خطة MVB-PH10.5 (§10).
2. [../../validation/phase-10.5-validation-report.md](../../validation/phase-10.5-validation-report.md).
