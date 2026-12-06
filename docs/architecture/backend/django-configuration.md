# مواصفة استراتيجية إعدادات Django (Django Configuration Strategy)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة استراتيجية إعدادات Django والبيئة — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.5-DOC-05 |
| **الخرج المرتبط** | BE-005 — Django Configuration Strategy |
| **الإصدار / الحالة** | 1.0 — Proposed (منفذة ومتحقق منها) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.5 — هندسة أساس الـ Backend |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

توثيق فصل الإعدادات عن الكود: البيئات الأربع، مصدر الحقيقة (Environment Variables)، الفشل السريع الآمن، وافتراضات آمنة — بلا أسرار في Git إطلاقاً.

## النطاق

- **يشمل:** base/development/testing/production، متغيرات البيئة، إثباتات الفحص.
- **لا يشمل:** نشر Production فعلي (خارج النطاق §18).

## التفاصيل التقنية

### 1) مبدئيات §11 — الحالة المنفذة

| المبدأ | التنفيذ |
|---|---|
| Environment Variables | كل القيم المتغيرة تُقرأ من البيئة (os.environ) + load_dotenv محلي بلا تجاوز |
| No Hardcoded Secrets | صفر أسرار — فحص المستودع الآلي يثبت (10.2 AC-12) |
| Separate Environment Settings | أربع وحدات إعدادات منفصلة ترث base |
| Secure Production Configuration | fail-fast: SECRET_KEY وPOSTGRES_* إلزامية بـ os.environ[...] — غيابها يوقف التشغيل فوراً |
| Configuration Validation | الفشل السريع عند الإقلاع + manage.py check في CI |
| Safe Defaults | الأساس: DEBUG=False · ALLOWED_HOSTS فارغ · المصادقة الافتراضية إغلاق (IsAuthenticated) |
| Secret Rotation Strategy | المفاتيح من البيئة/منصة أسرار النشر — الدوران لا يتطلب تغيير كود؛ DJANGO_SECRET_KEY قابلة للتبديل بجلسة إعادة تشغيل (توثيق السياسة هنا) |

### 2) مصفوفة البيئات المنفذة

| البيئة | القاعدة | DB | مزايا |
|---|---|---|---|
| base | مشتركة | — | مغلف API موحد · MIGRATION_MODULES · LOGGING · REST_FRAMEWORK |
| development | DEBUG=True · localhost | PostgreSQL من البيئة بافتراضات محلية موثقة | تفاصيل أخطاء محلية فقط |
| testing | سرعة وعزل | SQLite في الذاكرة · hasher سريع · Celery eager | لا وسيط ولا شبكة |
| production | fail-fast | PostgreSQL إلزامي · CONN_MAX_AGE=60 | HSTS · SSL redirect · كوكي آمنة · X-Frame DENY |

### 3) ملف .env.example (المبادئ §11)

أسماء المتغيرات وPlaceholders حصراً ([مطلوب]/[اختياري] — مجموعات 10.2 التسع + مجموعة الواجهة [10] من 10.4) — لا كلمات مرور حقيقية أو Tokens إطلاقاً.

## الاعتماديات

- [../../repository/root-configuration-files.md](../../repository/root-configuration-files.md) — توثيق .env.example.
- [django-settings-splits منطق base/dev/testing/production في config/settings/](../../../apps/backend/config/settings/base.py).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| اعتماد Configuration Strategy | المصفوفة المنفذة + مبدئيات §11 بحالتها |

## المراجع

1. خطة MVB-PH10.5 (§11).
2. [../../validation/phase-10.5-validation-report.md](../../validation/phase-10.5-validation-report.md).
