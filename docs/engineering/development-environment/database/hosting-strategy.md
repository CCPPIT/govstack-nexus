# استراتيجية استضافة قاعدة البيانات المحلية — Local Database Hosting Strategy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | استراتيجية الاستضافة المحلية (DBE-003 — §6) |
| **معرف الوثيقة** | MVB-PH11.1.5-DBE-003 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## الغرض

تحديد طريقة تشغيل PostgreSQL محلياً (§6) — **Local Database Strategy: PENDING DECISION (§1)** — دون تثبيت (§25).

## النطاق

الخيارات الثلاثة بمميزاتها وتحدياتها + مصفوفة القرار §6.4 — بجرد فعلي يوضح أي الخيارات له جسد قائم.

## التفاصيل التقنية

### 1) الخيارات الثلاثة — التقييم بالجسد الفعلي

| Option | المميزات/التحديات (§6 حرفياً) | الجسد الفعلي بالمستودع |
|---|---|---|
| A — Native Windows Installation | تشغيل مباشر · بلا Docker · سهولة Windows — مقابل إدارة خدمات محلية واختلاف أجهزة الفريق | **لا شيء قائم** — لا مثبت ولا موثق |
| B — Docker-Based PostgreSQL | Reproducible · توحيد الفريق · عزل · CI Integration — مقابل موارد وVolumes وNetworking | **قائم فعلاً كاملاً**: خدمة postgres بcompose (REP-009) — nexus_pgdata دائم + healthcheck + POSTGRES_* env + init.sql mount |
| C — WSL2-Based PostgreSQL | تجربة Linux قريبة — مقابل تعقيد الربط والصلاحيات | **لا شيء قائم** — WSL2 قرار محطة معلق (WSA-011.3) |

### 2) مصفوفة القرار (§6.4) — الحرفية

Initial Simplicity (A High · B Medium · C Medium) · Reproducibility (A Medium · B High · C Medium) · Isolation (A Medium · B High · C High) · Resource Overhead (A Low · B Medium · C Medium) · Team Consistency (A Medium · B High · C Medium) · Windows Integration (A High · B High · C Medium) · Operational Complexity (A Medium · B Medium · C High).

**"Decision: PENDING APPROVAL"** (حرفياً) — و**"يجب اختيار استراتيجية أساسية واحدة لتجنب تشغيل نسخ متعددة غير ضرورية من PostgreSQL على الجهاز نفسه"** (حرفياً — تخفيف خطر Multiple PostgreSQL Installations Medium).

### 3) الملاحظة الجوهرية

الخيار B هو **الوحيد ذو الجسد القائم** (compose كامل بأمر واحد docker-up + depends_on + حجم دائم) — لكن القرار النهائي (ADR-1381 الاستراتيجية · ADR-1382 Docker-vs-Native) معلق بالبوابة — ولا يُفترض اعتماده قبل الموافقة.

### 4) الحدود

لا تثبيت Native ولا تفعيل WSL2 ولا تعديل compose (§25: إنشاء Docker Compose فعلي محظور — والقائم يوثق كما هو).

## الاعتماديات

[postgresql-runtime-specification.md](postgresql-runtime-specification.md) · compose · ADR-1107 · قراري ADR-1381/1382 · WSA (WSL2 المعلق).

## معايير القبول

AC-04 (خيارات الاستضافة مُقارنة) — الخيارات الثلاثة والمصفوفة السباعية بالجسد الفعلي.

## المراجع

- [../local-services-architecture.md](../local-services-architecture.md) — الخدمات المحلية الأم · [../docker-architecture.md](../docker-architecture.md) · [database-tools-specification.md](database-tools-specification.md).
