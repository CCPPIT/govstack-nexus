# ملامح التطوير المحلية — Development Profiles

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | ملامح التطوير (LS-016 — §19) |
| **معرف الوثيقة** | MVB-PH11.1.6-LS-016 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## الغرض

توثيق الملامح الثلاثة (§19) — **"التوصية المبدئية هي البدء بتقييم Profile A ثم إضافة الخدمات عند ظهور Use Cases حقيقية"** (حرفياً) — دون تغيير التشغيل القائم (§24).

## النطاق

الملامح الثلاثة بالخدمات والاستخدام — مقابل الوضع الفعلي.

## التفاصيل التقنية

### 1) الملامح الثلاثة (§19) — مقابل الجسد الفعلي

| Profile | الخدمات (§19 حرفياً) | الوضع الفعلي |
|---|---|---|
| A — Minimal Development | Next.js · Django · PostgreSQL | **الأساس الموصى به للتقييم** — القائم بلا redis/celery (docker compose up postgres backend web فقط) ممكن بأمر الخدمات الانتقائي — التوصية تعتمد بقرار ADR-1434 |
| B — Standard Development | Next.js · Django · PostgreSQL · Local Email Testing · API Mocking | غير مكتمل القائم — خدمتاه المزائدتان (Email · Mocking) غائبتان (Should — بلا جسد) |
| C — Extended Development | Next.js · Django · PostgreSQL · Redis · Celery Worker · Local Email Testing · Object Storage · API Mocking | **الأقرب للقائم**: الخمس الحاويات (postgres · redis · backend · celery · web) — ناقص Email/Storage/Mocking الثلاثة — أي الإعلان القائم بين B وC |

### 2) القراءة الجوهرية

compose القائم (الخمس) يتجاوز التوصية المبدئية (A) — لكنه **إعلان معلن من مراحل معتمدة** وليس تثبيتاً جديداً — والاختبار لا يعتمد أياً منها (:memory: + EAGER) — فالتوصية تُطبَّق سياسياً: "البدء بتقييم A" يعني أن الاعتماد الرسمي للملف الأدنى يسبق توسعة الاستثمار — والقرار (ADR-1434 — Proposed) يوثق التقاطع دون إيقاف شيء قائم.

### 3) الحدود

لا تعديل compose ولا إنشاء ملفات profiles (§24) — الملامح وثائق تقييم لا مفاتيح تشغيل — تفعيل أي ملف بقرار مع 11.1.7.

## الاعتماديات

[service-inventory.md](service-inventory.md) · [resource-requirements.md](resource-requirements.md) · قرار ADR-1434 (Proposed) · 11.1.7.

## معايير القبول

AC-16 (ملامح التطوير موثقة) — الثلاثة بالتقاطع الفعلي والتوصية الحرفية.

## المراجع

- [../local-services-architecture.md](../local-services-architecture.md) — الأم · [local-services-readiness-report.md](local-services-readiness-report.md).
