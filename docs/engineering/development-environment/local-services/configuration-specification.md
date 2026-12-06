# مواصفة تكوين الخدمات المحلية — Service Configuration Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة التكوين (LS-012 — §14) |
| **معرف الوثيقة** | MVB-PH11.1.6-LS-012 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## الغرض

توثيق إعدادات كل خدمة وقواعد التكوين (§14) — دون تعديل القوالب (§24: إنشاء ملفات/مجلدات وتعديل إعدادات Windows محظورة).

## النطاق

متطلبات التكوين للخدمات الست + القواعد الست — بجرد فعلي للمجموعات القائمة.

## التفاصيل التقنية

### 1) متطلبات التكوين للخدمات الست (§14) — التوافق مع القائم

| Service | متطلبات §14 | القائم الفعلي |
|---|---|---|
| Redis | Host, Port, Authentication | REDIS_URL · CELERY_BROKER_URL (قاعدتا 0/1 — بلا auth — موثق LS-003) |
| Celery | Broker, Queue, Retry | CELERY_BROKER_URL + CELERY_RESULT_BACKEND + CELERY_TASK_ALWAYS_EAGER (testing) — بلا retry/queues معتمدة |
| Email | SMTP Host, Port, Sender | **غياب كامل** (لا EMAIL_* — LS-006) — التصميم جاهز بقرار |
| Object Storage | Endpoint, Bucket, Credentials | STORAGE_BACKEND=local · STORAGE_S3_ENDPOINT · STORAGE_S3_BUCKET (فارغة = غير مفعّل — تعليق حرفي) |
| Mock APIs | Base URL, Scenarios | بلا Mock قائم — integrations/ توثيقية حصراً |
| Webhooks | Signing Secret, Retry Policy | بلا Webhook قائم — تصميم مستقبلي |

### 2) القواعد الست (§14) — حالة كل قاعدة

1. لا تضع Secrets داخل Git → .gitignore + صفر أسرار (فحص آلي مستمر) **منفذ** · 2. لا تضع إعدادات Production في Local Environment → قوالب بيئات ×3 منفصلة + production إلزامي **منفذ** · 3. وثّق متغيرات البيئة → تعليق عربي لكل متغير ب.env.example (9 مجموعات) **منفذ** · 4. تحقق من الإعدادات قبل التشغيل → production يرفض غياب [مطلوب] + healthchecks للخدمتين **منفذ** · 5. امنع تسجيل Credentials في Logs → حقول السجل الأربعة المحدودة (BE-013) **منفذ** · 6. افصل إعدادات كل خدمة → مجموعات مستقلة بالقالب (REDIS · STORAGE · EXTERNAL · AI) **منفذ**.

### 3) الحدود

لا متغيرات جديدة (لا SMTP/Mock/Signing) · لا تعديل القالب القائم (§24) — المجموعات القائمة كافية للخدمات المعلنة.

## الاعتماديات

[service-inventory.md](service-inventory.md) · .env.example · [../database/configuration-specification.md](../database/configuration-specification.md) — DBE-010 · قرار ADR-1433 (Proposed).

## معايير القبول

AC-12 (متطلبات التكوين موثقة) — الست والست بالأدلة.

## المراجع

- [../backend/configuration-specification.md](../backend/configuration-specification.md) — BE-009 · [../backend/secrets-management-policy.md](../backend/secrets-management-policy.md) — BE-010.
