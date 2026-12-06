# استراتيجية تكوين البيئة والأسرار — Environment Configuration Strategy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | استراتيجية التكوين (CON-008 — الخرج CON-D08 · §9) |
| **معرف الوثيقة** | MVB-PH11.1.7-CON-008 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## الغرض

توثيق استراتيجية التكوين والأسرار (§9) — الفصل الرباعي والمتطلبات الثمانية — بجسد قائم مطبق.

## النطاق

الفصل الرباعي · المتطلبات الثمانية · الأسماء التوضيحية · الجسد.

## التفاصيل التقنية

### 1) الفصل الرباعي (§9.1 حرفياً)

**Application Configuration** (إعدادات التطبيق — settings) · **Container Configuration** (تعريف الحاوية — compose/Dockerfile) · **Environment Variables** (متغيرات البيئة — .env/env_file) · **Runtime Secrets** (الأسرار — تُدار لا تُخزن) — والجسد يطبق الفصل: settings ×4 منفصلة · compose env_file وتجاوزات معلنة · .env.example القالب · صفر أسرار (فحص آلي).

### 2) المتطلبات الثمانية (§9.2 حرفياً) — مقابل الجسد

| المتطلب | الجسد |
|---|---|
| عدم تخزين كلمات المرور داخل Dockerfile | **منفذ** — Dockerfiles بلا أسرار (env_file يمررها تشغيلياً) |
| عدم تضمين API Keys في Images | **منفذ** — .dockerignore (**/.env) يمنع السياق |
| عدم رفع .env الحقيقي إلى Git | **منفذ** — .gitignore (.env) + لا .env بالمستودع (فحص آلي) |
| توفير .env.example دون أسرار حقيقية | **منفذ** — القالب 9 مجموعات تعليقياً + "لا أسرار حقيقية هنا أبداً" |
| الفصل بين Development وTesting وProduction | **منفذ** — settings ×4 + قوالب بيئات ×3 |
| استخدام Secret Management في البيئات الإنتاجية | **منفذ جزئياً** — production يرفض غياب [مطلوب] — المدير بقرار نشر |
| تقييد صلاحيات قراءة الأسرار | معيار التطبيق عند أول نشر |
| عدم طباعة Secrets في Logs | **منفذ** — حقول السجل الأربعة المحدودة (BE-013) |

### 3) أسماء الفئات التوضيحية (§9.3 — بالحرفية)

APP_ENV · APP_DEBUG · DATABASE_URL · REDIS_URL · DJANGO_SECRET_KEY · ALLOWED_HOSTS · API_BASE_URL · OBJECT_STORAGE_ENDPOINT — **"هذه أسماء توضيحية فقط، ولا تمثل ملف إعدادات معتمداً"** — والجسد القائم (المجموعات التسع: POSTGRES · REDIS · DJANGO · STORAGE · EXTERNAL · AI ...) هو المعتمد تصميمياً — **بلا متغيرات جديدة** (§23) — وامتداد المجموعات بقرار (ADR-11181).

### 4) الاستراتيجية المستهدفة

نمط "القالب-الموحد + env_file + منع سياق البناء" (القائم) معيار التحويل — والأسرار إنتاجياً بSecret Manager (قرار ADR-11182) — وتقييد القراءة وعدم الطباعة معياران ملزمان لكل خدمة حاوية.

## الاعتماديات

[environment-separation.md](environment-separation.md) — CON-011 · [security-checklist.md](security-checklist.md) — SEC-CON-005 · قرار ADR-11181/11182.

## معايير القبول

AC-09 (تحديد Configuration Strategy) — الرباعية والثمانية · AC-10 (Secrets Protection) — المتطلبات 2-8 بالأدلة.

## المراجع

- [../local-services/configuration-specification.md](../local-services/configuration-specification.md) — LS-012 · [../backend/secrets-management-policy.md](../backend/secrets-management-policy.md) — BE-010.
