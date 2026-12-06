# مواصفة البيئة الافتراضية — Virtual Environment Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة البيئة الافتراضية (BE-003 — §6) |
| **معرف الوثيقة** | MVB-PH11.1.4-BE-003 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## الغرض

تصميم معمارية العزل بvenv (§6) — **venv "Proposed"** (§1) — دون إنشاء بيئة داخل المستودع (§25: إنشاء Virtual Environment محظور).

## النطاق

الغرض §6.1 الخماسي + الهيكل §6.2 + قواعد العزل §6.3 السبع + استراتيجية التفعيل §6.4 — بجرد فعلي.

## التفاصيل التقنية

### 1) الغرض الخماسي (§6.1)

عزل Dependencies · منع تعارض الحزم · توحيد بيئة التطوير · تقليل التأثير على Python System Installation · إعادة إنتاج بيئة المشروع.

### 2) الهيكل المقترح (§6.2) مقابل القائم

| عنصر §6.2 | الوضع الفعلي |
|---|---|
| `.venv/` | **مقترح ويستثنى من Git فعلاً** — .gitignore يحوي `.venv/` و`venv/` (لا بيئة داخل المستودع) |
| config/ | **قائم** — apps/backend/config (settings ×5 · celery.py · urls.py · wsgi/asgi) |
| modules/ | **قائم** — 16 وحدة مجال |
| shared/ | **قائم** — kernel مشترك بطبقاته |
| tests/ | **قائم** — unit + architecture |
| manage.py | **قائم** |
| pyproject.toml | **قائم** |

بيئة التحقق الحالية معزولة خارج المستودع (venv مؤقت ب/tmp) — مؤكدة العزل، غير مرفوعة.

### 3) قواعد العزل السبع (§6.3) — حالة كل قاعدة

1. كل Dependencies معزولة → pip install ".[dev]" داخل البيئة حصراً (Makefile/CI) · 2. لا تثبيت عالمي دون ضرورة → لا pip عالمي بالمستودع · 3. عدم مشاركة البيئة بين المشاريع → بيئة لكل clone · 4. **"عدم رفع `.venv` إلى Repository"** → .gitignore (.venv/ · venv/ · *.sqlite3) **منفذ فعلاً** · 5. توثيق الإنشاء → setup-dev.ps1: `python -m venv .venv` · 6. توثيق إعادة البناء → install ثم pip install -e ".[dev]" (Makefile help) · 7. لا Secrets داخل البيئة → .env خارجها وقاعدة §12.

### 4) استراتيجية التفعيل (§6.4) — العوامل الخمسة

- PowerShell Execution Policy: **"لا يتم تغيير Execution Policy تلقائياً؛ أي تغيير يحتاج مراجعة وموافقة"** (حرفياً — قيد مستمر من WSA-017).
- Python Interpreter Selection: requires-python >=3.12 + فحص setup-dev.ps1.
- VS Code Interpreter Configuration: .venv/Scripts/python.exe — **بلا إنشاء .vscode/ الآن** (قيود §25 — التصميم بلا تكوين).
- Environment Isolation: القواعد السبع أعلاه.
- Troubleshooting: تعطيل Activate.ps1 بسياسة التنفيذ → سيناريوهات موثقة مستقبلاً بعد التدقيق (BE-019).

### 5) الحدود

لا إنشاء .venv داخل المستودع الآن (§25) · لا تعديل سكربتات التفعيل القائمة · الحسم الرقمي للإصدار معلق بالتدقيق.

## الاعتماديات

[python-runtime-specification.md](python-runtime-specification.md) · setup-dev.ps1 · .gitignore · قراري ADR-1362/1361.

## معايير القبول

AC-04 (استراتيجية البيئة الافتراضية معرفة) — هذا الملف بقواعده السبع ودليل .gitignore/setup-dev.

## المراجع

- [developer-workflow.md](developer-workflow.md) — BE-017 (التفعيل بسير العمل).
- [../environment-isolation-model.md](../environment-isolation-model.md) — نموذج العزل الأم.
