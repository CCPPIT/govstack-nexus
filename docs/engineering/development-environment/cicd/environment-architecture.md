# معمارية البيئات — Environment Architecture

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية البيئات (D-111506 — §10) |
| **معرف الوثيقة** | MVB-PH11.1.15-D-111506 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## الغرض

توثيق الفصل بين البيئات (§10) — **"يجب الفصل بين البيئات وفق مسؤولياتها"** — بجرد فعلي غني بالبنية القائمة.

## النطاق

الخماسية · العزل الثماني · حماية البيانات.

## التفاصيل التقنية

### 1) فصل البيئات (§10.1 — الخماسية) والجسد الحي

| Environment | Purpose | الجرد |
|---|---|---|
| Local | التطوير المحلي | **حي فعلاً** (dev trio — settings ×5) |
| Development | التكامل التطويري | **موجود فعلاً** (infrastructure/environments/development — README + .env.example) |
| Testing | الاختبارات الآلية | **حي فعلاً** (:memory: — DJANGO_SETTINGS_MODULE testing) |
| Staging | محاكاة ما قبل الإنتاج | **موجود فعلاً** (infrastructure/environments/staging — README + .env.example — سلف CFG) |
| Production | تشغيل النظام الفعلي | **موجود فعلاً** (infrastructure/environments/production — README + .env.example — بلا نشر — §28) |

— **والبنية الثلاثية المقترحة (§23) موجودة فعلاً بالجرد** — فجوة staging السلفية (CFG-002 — "فجوة staging.py الموثقة") مستكملة على مستوى البيئات.

### 2) متطلبات العزل (§10.3 — الثمانية) والحرفية الحاكمة

Independent Configuration · Appropriate Credentials · Database Isolation (**متحقق فعلاً**: :memory: للحاوية الحي وفصل سلاسل DBE) · Access Control · Logging Strategy · Monitoring · Network Restrictions · Data Protection Rules — **والحرفية الحاكمة: "يجب منع استخدام Production Credentials في بيئات Development أو Testing"** — متسقة حرفياً مع القاعدة الحرجة السلفية (CFG-002 — "يمنع Production Secrets أو Production Database بالتطوير أو الاختبار" — لا flip).

### 3) حماية بيانات الإنتاج (§10.4)

**"لا يجوز نسخ بيانات المواطنين أو البيانات الحكومية الحقيقية إلى بيئات التطوير والاختبار دون أساس قانوني وسياسة أمنية معتمدة"** — **"الأصل هو استخدام Synthetic Data أو بيانات منزوعة الهوية وفق سياسة موثقة"** — متسقة حرفياً مع منع بيانات المواطنين السلفي (§4.2 — D-111208/D-111302) — والقرار ADR-111508.

## الاعتماديات

[../configuration/environment-separation.md](../configuration/environment-separation-specification.md) — CFG-002 السلفي · [../database/environment-isolation-specification.md](../database/environment-isolation-specification.md) — DBE · [../../../../../infrastructure/environments/](../../../../infrastructure/environments/) — الحي · قرار ADR-111508.

## معايير القبول

AC-09 (تحديد Environment Separation) — الخماسية بالجرد الحي والعزل الثماني والحرفيتان.

## المراجع

- [environment-promotion-policy.md](environment-promotion-policy.md) — D-111507 · [../../../../../infrastructure/environments/staging/.env.example](../../../../infrastructure/environments/staging/.env.example) — قيم آمنة حي · قرار ADR-111508.
