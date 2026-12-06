# معمارية خدمة Redis — Redis Architecture

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية Redis (LS-003 — §5) |
| **معرف الوثيقة** | MVB-PH11.1.6-LS-003 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## الغرض

توثيق معمارية Redis (§5) — **Decision: CONDITIONAL — PENDING APPROVAL** (§5.5 حرفياً) — دون تثبيت جديد (§24: Redis Installation NOT AUTHORIZED).

## النطاق

الاستخدامات الخمسة §5.1 + المعمارية §5.2 + حدود الاستخدام §5.3 + معايير القرار §5.4 + متطلبات الأمن §5.5 — بجرد فعلي.

## التفاصيل التقنية

### 1) الاستخدامات المحتملة الخمسة (§5.1)

Caching · Message Brokering · Temporary Data · Rate Limiting Support · Distributed Coordination — والقائم: Brokering وحدها مفعّل فعلياً باتجاه واحد (CELERY_BROKER_URL — قاعدة 1) + تخزين نتائج (REDIS_URL — قاعدة 0) — **صفر استخدام Redis داخل modules** (فحص آلي: لا استيراد redis بالوحدات — العزل البنيوي).

### 2) المعمارية (§5.2) — القائم يطابق الفرعية

Django Application → Task Submission (workers/tasks) → Redis (وسيط — redis:7-alpine) → Worker Processes (nexus-celery) — والفرع الآخر (Cache Operations) **غير مستخدم بعد** — بلا عميل كاش بالكود.

### 3) حدود الاستخدام (§5.3) — الفصل الثلاثي

Cache Data · Broker Data · Temporary Operational Data — **والقائم يطبق الفصل حرفياً**: Broker بقاعدة مستقلة (CELERY_BROKER_URL redis://localhost:6379/1) ونتائج/عام بقاعدة أخرى (REDIS_URL redis://localhost:6379/0) — تعليق compose الحرفي: "خدمة Redis: التخزين المؤقت + وسيط طوابير Celery" وقاعدتا الاتصال (REDIS_URL redis://redis:6379/0 — "Redis العام عبر خدمة redis" · CELERY_BROKER_URL redis://redis:6379/1 — "وسيط Celery عبر خدمة redis") — التقييم المنطقي للعزل معلق بقرار ADR-1419 (Pending).

### 4) معايير اعتماد Redis (§5.4) — الأربعة مقابل الوضع

1. Distributed Caching → غير مستخدم (لا كاش بالكود) · 2. Celery Broker → **المفعّل الوحيد فعلياً** (وسيط المهام) · 3. Shared Temporary State → غير مستخدم · 4. High-Frequency Cache Operations → غير مستخدم.

**"لا يتم إضافة Redis لمجرد أن المنصة تستخدم Django"** (حرفياً) — والإعلان القائم (compose + env [مطلوب]) من مراحل معتمدة — الحسم بقرار ADR-1418 (Conditional).

### 5) متطلبات الأمن الستة (§5.5)

عدم تعريض Redis للإنترنت (المنفذ 6379 معلن للمضيف — نفس وضع 5432 — المعالجة بقرار ADR-1429) · تقييد الوصول (شبكة compose داخلية للخدمات) · Credentials عند الحاجة (بلا كلمة مرور حالياً — Redis محلي بدون auth — موثق) · بلا بيانات حساسة دون ضوابط (المهام فقط) · مراقبة الذاكرة (بلا أداة — README monitoring معلن) · سياسة انتهاء صلاحية (appendonly no — بلا تخزين دائم للكاش — تعليق compose "بدون سجل إلحاقي في التطوير").

### 6) الحدود

لا تثبيت Redis جديد ولا تغيير الحاوية (§24) · لا استخدام كاش جديد بالكود — الوثيق يجمد الوضع.

## الاعتماديات

[worker-architecture.md](worker-architecture.md) · [service-inventory.md](service-inventory.md) · قراري ADR-1418/1419 · ADR-1377 (11.1.4 — Redis Requirement السلف).

## معايير القبول

AC-03 (حاجة Redis مقيَّمة) — الأربعة بالوضع والحرفية.

## المراجع

- [../backend/background-processing-assessment.md](../backend/background-processing-assessment.md) — BE-012 · [security-specification.md](security-specification.md) — LS-013.
