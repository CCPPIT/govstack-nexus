# مواصفة اختبار الخدمات المحلية — Local Services Testing Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة الاختبار (LS-017 — §18) |
| **معرف الوثيقة** | MVB-PH11.1.6-LS-017 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## الغرض

توثيق استراتيجية اختبار الخدمات (§18) — والحرفية الحاكمة: **"يجب اختبار الخدمات المعتمدة فقط، وعدم إضافة اختبارات لخدمات لم يتم اختيارها"** — دون اختبارات جديدة (§24: إنشاء ملفات محظور).

## النطاق

جدول الاختبارات الأحد عشر §18 — بالحالة الفعلية.

## التفاصيل التقنية

### 1) اختبارات الخدمات الأحد عشر (§18) — الحالة

| Test | Purpose | الحالة |
|---|---|---|
| Service Availability | Verify Service Startup | healthchecks compose (postgres · redis) — بلا اختبارات pytest خدمية |
| Redis Connectivity | Verify Cache/Broker Access | ضمني بEAGER (يتجاوز الوسيط) — بلا اختبار اتصال فعلي (عزل الاختبار حرفياً) |
| Worker Execution | Verify Background Task | **حي** — EAGER يجري المسار (ping) — testing.py CELERY_TASK_ALWAYS_EAGER=True |
| Email Capture | Verify Outgoing Email | بلا خدمة بريد — معلق بقرار ADR-1422 |
| Storage Upload | Verify File Handling | بلا تخزين منفذ — معلق بقرار ADR-1423 |
| Storage Download | Verify File Retrieval | معلق بقرار ADR-1423 |
| Mock API Response | Verify Integration Adapter | بلا Mock — pytest mocking بالكود كافٍ حالياً |
| Webhook Validation | Verify Event Authenticity | بلا webhooks — معلق بقرار ADR-1425 |
| Service Isolation | Verify Environment Boundaries | **حي** — :memory: + EAGER + شبكات منفصلة (فحص "صفر استيراد redis بالوحدات" آلي) |
| Failure Simulation | Verify Recovery Behavior | restart unless-stopped + healthchecks تشخيصياً — بلا اختبارات فشل |
| — (النمط العام) | — | الاختبارات الحية 22 منها 4 observability — صفر اختبارات خدمات جديدة مضافة |

### 2) الحرفية التطبيقية

القائمة الحية تختبر "الخدمات المعتمدة فعلياً" بالتصميم العكسي: لا اختبار خدمة بلا اعتماد — وWorker Execution تُختبر عبر EAGER (بلا حاوية) — وهذا أنقى عزل ممكن — وكل خدمة مستقبلية تضيف اختباراتها بقرار اعتمادها (جاهزية ADR-1435 — Proposed).

### 3) الحدود

لا ملفات اختبار جديدة (§24) · لا اختبار خدمات غير معتمدة (الحرفية) — الحزمة المجمدة (22) تتجمد.

## الاعتماديات

[worker-architecture.md](worker-architecture.md) · [../backend/testing-specification.md](../backend/testing-specification.md) — BE-014 · قرار ADR-1435 (Proposed).

## معايير القبول

AC-17 (استراتيجية الاختبار معرفة) — الأحد عشر بالحالة والحرفية.

## المراجع

- [../database/testing-specification.md](../database/testing-specification.md) — DBE-014 · [local-services-readiness-report.md](local-services-readiness-report.md).
