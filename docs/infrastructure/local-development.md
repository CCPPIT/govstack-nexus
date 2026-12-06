# دليل بيئة التطوير المحلية — GOVSTACK NEXUS

> البيئة المستهدفة الرسمية: **Windows + VS Code + PowerShell** (القسم 15 من خطة المرحلة).
> **حالة التحقق المحلي في المرحلة 11.2:** اجتازت واجهة الويب وBackend فحوصهما المحلية؛ لم يُشغّل GitHub Actions أو Docker الفعليين. راجع [تقرير المرحلة 11.2](../reports/phase-11.2-baseline-and-remediation.md) للأدلة والعوائق المفتوحة.

## الإصدارات المستهدفة وحالة التحقق المحلي

| الأداة | الإصدار المستهدف | الحالة المحلية الموثقة |
|---|---|---|
| Node.js | 20.x في CI، والحد الأدنى 20.11 | المتاح محلياً 24.21.0؛ واجتازت فحوص الواجهة على الجهاز. |
| pnpm | 9.15.9 | ثبت محلياً واجتازت فحوص التنسيق والواجهة والبناء. |
| Python | 3.12 في CI، والحد الأدنى في المشروع 3.12 | ثبتت الاعتماديات محلياً على Python 3.12.14 في venv منشأة دون `ensurepip` وبواسطة `pip --python`. |
| Django | 5.2 LTS، والقفل الحالي 5.2.20 | ثبت محلياً؛ `manage.py check --settings=config.settings.testing` نجح. |
| PostgreSQL | 16 | صورة Compose معرفة؛ تشغيل الحاوية واتصال القاعدة غير متحققين محلياً. |
| Redis | 7 | صورة Compose معرفة؛ تشغيل الحاوية واتصال Redis غير متحققين محلياً. |
| Docker Desktop | أحدث إصدار مستقر | Docker CLI متاح، لكن Docker daemon لم يتصل محلياً. |

## التجهيز خطوة بخطوة (PowerShell)

```powershell
# 1) استنساخ المستودع
git clone <repo-url>  # استنساخ المشروع
Set-Location govstack-nexus  # الدخول إلى مجلد المستودع

# 2) تشغيل سكربت التجهيز الرسمي (يفحص الأدوات + ينشئ .env + يثبت الاعتماديات + ينشئ venv)
powershell -ExecutionPolicy Bypass -File scripts/development/setup-dev.ps1  # تجهيز الواجهة وبيئة Backend من ملفات القفل

# 3) تشغيل خدمات البنية التحتية (PostgreSQL + Redis)
docker compose -f infrastructure/docker/docker-compose.yml up -d postgres redis  # تشغيل الخدمات المطلوبة بعد توفر Docker

# 4) تطبيق ترحيلات قاعدة البيانات
Set-Location apps/backend  # الدخول إلى مجلد Backend
.\.venv\Scripts\Activate.ps1  # تفعيل بيئة Python المحلية
python manage.py migrate  # تطبيق ترحيلات قاعدة التطوير
Set-Location ../..  # العودة إلى جذر المستودع

# 5) تشغيل خوادم التطوير
pnpm dev  # تشغيل واجهة الويب في نافذة PowerShell الأولى
Set-Location apps/backend  # الدخول إلى Backend في نافذة PowerShell ثانية
.\.venv\Scripts\Activate.ps1  # تفعيل بيئة Python في النافذة الثانية
python manage.py runserver  # تشغيل Django محلياً على المنفذ 8000
```

## نقاط التحقق السريعة

| الفحص | الأمر | الحالة الحالية |
|---|---|---|
| صحة هيكل المستودع | `python scripts/validation/validate-structure.py` | نجح محلياً في 54 فحصاً. |
| صحة Backend | `python manage.py check --settings=config.settings.testing` | نجح على Python 3.12.14؛ لا توجد مشكلات. |
| Ruff | `ruff check .` و`ruff format --check .` | نجح الفحص والتنسيق؛ 107 ملفات منسقة. |
| اختبارات الوحدة | `python -m pytest tests/unit -q -p no:cacheprovider` | نجحت 15 وحدة؛ فاحص المرحلة السابقة اجتاز مجموعة Backend الكاملة ضمن نتيجة 160/160. |
| فحص صحة API | `curl http://localhost:8000/api/health/` | يتطلب تشغيل Backend؛ النتيجة غير متحققة في هذا الخط الأساس. |
| واجهة الويب | المتصفح على `http://localhost:3000` | اجتاز البناء؛ التشغيل التفاعلي لا يعد متحققاً بهذا الفحص. |

## خدمات Docker Compose

| الخدمة        | المنفذ | الغرض                     |
| ------------- | ------ | ------------------------- |
| postgres      | 5432   | قاعدة البيانات الأساسية   |
| redis         | 6379   | الكاش + وسيط Celery       |
| backend       | 8000   | Django مع ترحيلات تلقائية |
| celery-worker | —      | عامل المهام الخلفية       |
| web           | 3000   | Next.js وضع التطوير الحي  |
