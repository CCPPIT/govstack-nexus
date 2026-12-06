# مواصفة تكوين الخلفية — Backend Configuration Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تكوين الخلفية (CFG-004 — الخرج CFG-D04 · §7) |
| **معرف الوثيقة** | MVB-PH11.1.9-CFG-004 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## الغرض

توثيق معمارية Django Settings (§7) — والحرفية: **"هذه بنية مقترحة، ويجب مراجعتها مع بنية Django الفعلية قبل إنشائها"** — بجرد فعلي للبنية القائمة وفجوتها الموثقة ومتطلبات الأمن الثمانية.

## النطاق

البنية المقترحة · مسؤوليات الملفات · الفئات الخمس عشرة · الأمن الثماني · الجسد.

## التفاصيل التقنية

### 1) البنية المقترحة مقابل الجسد الفعلي (§7.1 — بالحرفية)

المقترح: config/settings/{__init__ · base · development · testing · **staging** · production}.py — **"هذه بنية مقترحة، ويجب مراجعتها مع بنية Django الفعلية قبل إنشائها"** — والجسد الفعلي: `apps/backend/config/settings/` بنفس الملفات **باستثناء staging.py** (فجوة موثقة — بيئة Staging بلا وحدة إعدادات — قرار إنشائها ADR-11199/CFG-002 بعد البوابة) — وapps/backend مساراً فعلياً (خلف apps/).

### 2) مسؤوليات الملفات (§7.2 — الحرفي) بالجسد

base.py (الإعدادات المشتركة — "الأساس فارغ بأمان" · DEBUG=False) · development.py (إعدادات التطوير — DEBUG=True محلياً) · testing.py (إعدادات الاختبار — :memory: + EAGER + MD5) · staging.py (إعدادات ما قبل الإنتاج — **فجوة**) · production.py (إعدادات الإنتاج — الإلزامي [مطلوب] · ALLOWED_HOSTS من DJANGO_ALLOWED_HOSTS env حصراً).

### 3) فئات التكوين الخلفي (§7.3 — الخمس عشرة)

Django Secret Key · Debug Mode · Allowed Hosts · Database Configuration · CORS Configuration · CSRF Configuration · Authentication Settings · Token Configuration · Cache Configuration · Logging Configuration · Email Configuration · File Storage Configuration · External API Configuration · Security Headers · Static and Media Files — والجسد يغطيها: SECRET_KEY/DJANGO_DEBUG/ALLOWED_HOSTS/POSTGRES_*/CSR CSRF/REDIS/LOG_*/STORAGE_*/EXTERNAL_*/AI_* بالقالب — والبريد (Email Configuration) فئة مؤجلة بقرار ADR-1422 (صفر EMAIL_ بالإعدادات — فحص آلي).

### 4) متطلبات الأمن (§7.4 — الثمانية) مقابل الجسد

| المتطلب | الجسد |
|---|---|
| DEBUG معطل في Production | منفذ — "معطل إلزامياً في الإنتاج" (حرفياً) |
| SECRET_KEY مستقل لكل بيئة | منفذ قالباً — placeholder لكل بيئة، الحقيقي بلا ملفات |
| تقييد ALLOWED_HOSTS | منفذ — الإنتاج من env حصراً، التطوير localhost فقط |
| CORS وفق مصادر معتمدة | CSRF_TRUSTED_ORIGINS بالقالب + BE-016 |
| عدم استخدام إعدادات تطوير في Production | منفذ — ملفات منفصلة + DJANGO_SETTINGS_MODULE |
| عدم تخزين كلمات مرور قواعد البيانات بGit | منفذ — placeholders فقط + لا .env (فحص آلي) |
| التحقق من القيم عند بدء التطبيق | منفذ — production يرفض غياب [مطلوب] (استثناء محسوب) |
| عدم إظهار الأسرار في Tracebacks أو Logs | منفذ — حقول السجل الأربعة (BE-013) |

### 5) الاستراتيجية المستهدفة

البنية القائمة نمطاً معتمداً — وstaging.py وإنشاء أي ملف بقرار معتمد (§24: تعديل Django Settings محظور) — والفئات الخمس عشرة مرجع امتداد المجموعات (لا قيم جديدة بلا قرارات) — وسلف BE-009/010 مرجعا البنية والأسرار.

## الاعتماديات

[../backend/configuration-specification.md](../backend/configuration-specification.md) — BE-009 · [../backend/secrets-management-policy.md](../backend/secrets-management-policy.md) — BE-010 · قرار ADR-11199/11202.

## معايير القبول

AC-04 (توثيق Backend Configuration) — البنية والمسؤوليات والخمس عشرة والثمانية بالجسد والفجوة.

## المراجع

- [environment-separation-specification.md](environment-separation-specification.md) — staging فجوة CFG-002 · [configuration-loading-specification.md](configuration-loading-specification.md) — CFG-007.
