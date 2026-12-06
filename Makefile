# =====================================================================
# واجهة الأوامر الموحدة — GOVSTACK NEXUS (الخرج ROOT-011)
# ملاحظة Windows إلزامية (§13): GNU Make غير مثبت افتراضياً على Windows؛
# البديل الرسمي المتوافق: scripts/development/dev-commands.ps1 (PowerShell)
# البادئة ">" بدل Tab لتفادي مشاكل المحررات (انظر .editorconfig)
# =====================================================================
.RECIPEPREFIX := >               # تغيير بادئة الأوامر من Tab إلى ">"

.PHONY: help install lock-python dev build lint test typecheck format format:check clean docker-up docker-down  # أهداف غير مرتبطة بملفات

help:                            # عرض الأوامر المتاحة ومكافئات PowerShell
>@echo "الأوامر: install | lock-python | dev | build | lint | test | typecheck | format | format:check | clean | docker-up | docker-down" # عرض أوامر Make المتاحة
>@echo "على Windows (بلا Make): powershell -File scripts/development/dev-commands.ps1 -Command <الاسم>"

lock-python:                     # إعادة توليد أقفال التشغيل والتطوير لـ Backend
>cd apps/backend && .venv/bin/pip-compile --all-build-deps --allow-unsafe --strip-extras --output-file requirements.lock pyproject.toml && .venv/bin/pip-compile --all-build-deps --extra dev --allow-unsafe --strip-extras --output-file requirements-dev.lock pyproject.toml # توليد ملفي القفل من أدوات البيئة المعزولة

install:                         # تثبيت اعتماديات Monorepo (pnpm) ثم الـ Backend (pip)
>pnpm install
>cd apps/backend && python -m venv --without-pip .venv && python -m pip --python .venv install -r requirements-dev.lock && python -m pip --python .venv install --no-build-isolation --no-deps -e . # إعداد بيئة Backend وتثبيت قفلها دون ensurepip

dev:                             # تشغيل وضع التطوير عبر Turborepo
>pnpm run dev

build:                           # بناء إنتاجي منسق مع كاش Turborepo
>pnpm run build

lint:                            # فحص الجودة: ESLint (JS/TS) + Ruff (Python)
>pnpm run lint
>cd apps/backend && .venv/bin/ruff check . # فحص Python من البيئة الافتراضية

test:                            # الاختبارات: وحدة الـ Backend (Python مستقل عن pnpm — القاعدة 6/7 من REP-005)
>cd apps/backend && .venv/bin/python -m pytest tests/unit -q # تشغيل اختبارات Backend من البيئة الافتراضية

typecheck:                       # فحص أنواع TypeScript في كل الحزم
>pnpm run typecheck

format:                          # التنسيق الآلي: prettier (JS/TS/JSON/YAML) + ruff format (Python)
>pnpm run format
>cd apps/backend && .venv/bin/ruff format . # تنسيق Python من البيئة الافتراضية

format:check:                    # فحص الالتزام بالتنسيق دون تعديل (بوابة CI — AC-08)
>pnpm run format:check
>cd apps/backend && .venv/bin/ruff format --check . # فحص تنسيق Python من البيئة الافتراضية

clean:                           # تنظيف مخرجات البناء والذاكرة المؤقتة (لا يمس الملفات المصدرية أبداً)
>rm -rf .turbo apps/web/.next apps/web/tsconfig.tsbuildinfo coverage
>find apps/backend -name "__pycache__" -type d -exec rm -rf {} + 2>/dev/null || true

docker-up:                       # تشغيل خدمات التطوير (PostgreSQL + Redis + ...)
>docker compose -f infrastructure/docker/docker-compose.yml up -d

docker-down:                     # إيقاف خدمات التطوير
>docker compose -f infrastructure/docker/docker-compose.yml down
