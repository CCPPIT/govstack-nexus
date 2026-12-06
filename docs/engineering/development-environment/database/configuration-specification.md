# مواصفة تكوين قاعدة البيانات — Database Configuration Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة التكوين (DBE-010 — §13) |
| **معرف الوثيقة** | MVB-PH11.1.5-DBE-010 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## الغرض

توثيق إدارة تكوين قاعدة البيانات (§13) — **"هذه أسماء توضيحية فقط"** (§13.1 حرفياً) — دون تعديل التكوين (§25).

## النطاق

فئات التكوين الست + القواعد السبع §13.2 — بجرد فعلي للأسماء القائمة.

## التفاصيل التقنية

### 1) فئات التكوين الست (§13.1) — التوافق مع القائم

| الفئة التوضيحية | القائم الفعلي (نفس الدلالة) | الموضع |
|---|---|---|
| DB_HOST | POSTGRES_HOST | .env.example [مطلوب] + development.py + compose (postgres داخل الشبكة) |
| DB_PORT | POSTGRES_PORT=5432 | .env.example + development.py |
| DB_NAME | POSTGRES_DB=govstack_nexus | .env.example + compose + development.py |
| DB_USER | POSTGRES_USER=nexus_dev | .env.example + compose + development.py |
| DB_PASSWORD | POSTGRES_PASSWORD | .env.example (تطوير فقط) + production إلزامي |
| DB_SSLMODE | بلا متغير قائم | مستقبلي بقرار ADR-1398 (SSL/TLS Strategy) |

### 2) القواعد السبع (§13.2) — حالة كل قاعدة

1. عدم تخزين Password داخل Git → .gitignore (.env · .env.*.local) + صفر أسرار بالكود (فحص آلي) **منفذ** · 2. استخدام Environment Variables أو Secret Manager مناسب → os.environ حصراً + Secret Manager بقرار نشر (قاعدة §12.2) **منفذ/مكمل** · 3. فصل Development عن Testing → قوالب منفصلة + testing بلا اتصال خارجي أصلاً **منفذ** · 4. التحقق من الإعدادات عند التشغيل → production بقاموس os.environ[...] الإلزامي (يرفض غياب المفتاح) **منفذ** · 5. منع عرض Credentials في Logs → حقول السجل الأربعة المحدودة (BE-013) **منفذ** · 6. عدم مشاركة Production Credentials → بلا قاعدة إنتاج + إلزامية بيئتها **منفذ** · 7. توثيق إعدادات الاتصال دون كشف أسرار → تعليق عربي لكل متغير ب.env.example ("قيمة تطوير فقط") **منفذ**.

### 3) الحدود

لا متغيرات جديدة (لا DB_SSLMODE الآن) · لا تعديل القوالب (§25) — التوثيق الحي هو المرجع.

## الاعتماديات

[../backend/secrets-management-policy.md](../backend/secrets-management-policy.md) — BE-010 (الأم) · [environment-isolation-specification.md](environment-isolation-specification.md) · قرار ADR-1390 (Proposed).

## معايير القبول

AC-12 (سياسة التكوين موثقة) — الست والسبع بالأسماء الفعلية.

## المراجع

- [.env.example (الجذر)](../../../../.env.example) · [../backend/configuration-specification.md](../backend/configuration-specification.md) — BE-009.
