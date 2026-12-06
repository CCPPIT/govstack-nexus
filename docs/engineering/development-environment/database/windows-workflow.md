# سير عمل قاعدة البيانات على Windows — Windows Database Workflow

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سير العمل على Windows (DBE-017 — §19 + §20) |
| **معرف الوثيقة** | MVB-PH11.1.5-DBE-017 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## الغرض

توثيق سير عمل المطور مع القاعدة على Windows/PowerShell (§19 + §20) — **"الأوامر النهائية ستحدد بعد اعتماد طريقة استضافة PostgreSQL والأدوات والإصدارات"** (حرفياً) — فالأوامر أدناه قائمة العمل الحالية، والحسم بعد القرارات.

## النطاق

دعم §19 الثماني + التشخيص الخمسي + تدفق §20 العشري — بجرد فعلي.

## التفاصيل التقنية

### 1) دعم Windows/PowerShell (§19) — الثمانية

PostgreSQL Installation Strategy (قرار الاستضافة معلق — الحاوية القائمة الحل المؤقت) · PostgreSQL Service Management (restart unless-stopped + docker-up/down) · psql Command Availability (داخل الحاوية — لا تثبيت مضيف §25) · Windows Path Compatibility (مسارات compose النسبية) · PowerShell Commands (الأوامر أدناه قابلة التشغيل مباشرة) · VS Code Integration (بلا تكوين — §25) · Local Network Connectivity (5432 معلن للمضيف) · Docker Compatibility عند اعتماده (**معتمد فعلاً بالحاوية**).

### 2) التشخيص الخمسي (§19) — المداخل الموثقة

| المشكلة | المدخل التشخيصي |
|---|---|
| Port Conflicts | تحقق المنفذ 5432 للمضيف قبل docker-up (netstat) |
| Service Startup | سجلات الحاوية + حالة healthcheck (docker compose ps) |
| Authentication Failures | مراجعة POSTGRES_* ب.env مقابل قيم التهيئة الأولى (الحجم الدائم يحفظ credentials الأولى) |
| Connection Refused | الجاهزية (pg_isready) + POSTGRES_HOST (postgres داخل الشبكة لا localhost للحاويات) |
| Permission Errors | صلاحيات المجلدات المحمولة (init mount قراءة فقط) |

**"لا يتم تغيير خدمات Windows أو المنافذ أو Firewall دون موافقة"** (حرفياً) — قيد مستمر.

### 3) تدفق §20 العشري — بالأوامر القائمة

Start Database Environment → `docker compose -f infrastructure/docker/docker-compose.yml up -d` (Makefile docker-up) · Verify PostgreSQL Availability → healthcheck pg_isready تلقائياً · Verify Connection → تشغيل backend (depends_on service_healthy) أو psql عبر الحاوية · Start Django Backend → python manage.py runserver أو خدمة backend · Run Database Migrations → migrate --noinput (الخدمة تفعله عند الإقلاع) · Develop Feature → طبقات الوحدة · Run Database Tests → pytest (على :memory:) · Review Schema Changes → PR + حوكمة الترحيل · Validate Data Integrity → اختبارات القيود · Document Changes → وثائق القرار.

## الاعتماديات

[hosting-strategy.md](hosting-strategy.md) · [../backend/developer-workflow.md](../backend/developer-workflow.md) — BE-017 · [../workstation-architecture.md](../workstation-architecture.md) · قرار ADR-1399 (Proposed).

## معايير القبول

AC-19 (توافق Windows مراجع) — الثمانية والخمسي والعشري بالأوامر القائمة.

## المراجع

- [../local-services-architecture.md](../local-services-architecture.md) — الخدمات المحلية · [database-readiness-report.md](database-readiness-report.md).
