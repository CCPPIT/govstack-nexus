# سياسة إدارة الأسرار — Secrets Management Policy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سياسة إدارة الأسرار (BE-010 — §12) |
| **معرف الوثيقة** | MVB-PH11.1.4-BE-010 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## الغرض

توثيق سياسة المتغيرات والأسرار (§12) — أعلى مخاطر §24 القائمة (Insecure Configuration — Critical) — دون تعديل ملفات بيئة (§25).

## النطاق

فئات التكوين §12.1 (الست) + القواعد الأمنية §12.2 (الثماني) — بجرد فعلي.

## التفاصيل التقنية

### 1) فئات التكوين الست (§12.1) — **"هذه أسماء أمثلة فقط، وليست إعدادات فعلية"** (حرفياً)

Application (APP_ENV) · Database (DATABASE_URL) · Security (SECRET_KEY) · API (API Configuration) · Cache (REDIS_URL) · External Services (Provider Credentials) — والفعلي: أسماء المستودع الموحدة هي DJANGO_SECRET_KEY · POSTGRES_* · REDIS_URL · CELERY_BROKER_URL · EXTERNAL_EXAMPLE_API_KEY · AI_API_KEY (ب.env.example بقيمها التوضيحية الفارغة/التجريبية).

### 2) القواعد الأمنية الثماني (§12.2) — حالة كل قاعدة

| # | القاعدة الحرفية | الحالة الفعلية |
|---|---|---|
| 1 | منع وضع Secrets في Git | .gitignore (.env · .env.local · .env.*.local) + صفر أسرار بالكود (فحص آلي مستمر) |
| 2 | استخدام `.env.example` للقيم التوضيحية غير السرية | قائم — 9 مجموعات بقيم تجريبية/فارغة + "لا أسرار حقيقية هنا أبداً" |
| 3 | تجاهل ملفات `.env` المحلية | قائم — .gitignore |
| 4 | منع إظهار Secrets في Logs | سياسة §15 (لا سجلات حساسة) + منسق السجلات بحقول محدودة (level/logger/message/request_id) |
| 5 | عدم مشاركة Credentials بين البيئات | DJANGO_SECRET_KEY لكل بيئة + POSTGRES_PASSWORD تطوير فقط |
| 6 | Secret Manager عند الحاجة بالبيئات المستضافة | معلق — بقرار النشر (خارج نطاق 11.1) |
| 7 | تدوير المفاتيح وفق سياسة أمنية | معلق — بمراحل Security (§15 الحرفي: الاحتفاظ والصلاحيات بمراحلها) |
| 8 | التحقق من المتغيرات المطلوبة عند بدء التطبيق | قائم — production يرفض غياب [مطلوب] (قاعدة .env.example الإلزامية) |

### 3) خطوط الحالة

هذه السياسة تصميم-وثائقية — أياً منها لا يتطلب تعديل ملفات الآن — والفحص الآلي (صفر أسرار) مستمر بكل مرحلة.

## الاعتماديات

[configuration-specification.md](configuration-specification.md) · .env.example · .gitignore · قراري ADR-1374/1378 · [../development-security-baseline.md](../development-security-baseline.md).

## معايير القبول

AC-11 (سياسة الأسرار موثقة) — الثماني بجرد فعلي — تخفيف خطر Insecure Configuration (Critical).

## المراجع

- [backend-security-specification.md](backend-security-specification.md) — BE-016 · [logging-specification.md](logging-specification.md) — BE-013.
