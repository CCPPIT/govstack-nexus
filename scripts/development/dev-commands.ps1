# =====================================================================
# واجهة الأوامر الموحدة عبر PowerShell — GOVSTACK NEXUS (ROOT-011)
# البديل الرسمي لـ Makefile على Windows (§13: لا نفترض تثبيت Make افتراضياً)
# الاستخدام: powershell -File scripts/development/dev-commands.ps1 -Command <install|dev|build|lint|test|typecheck|format|clean>
# =====================================================================
param(                                                           # معاملات السكربت
    [Parameter(Mandatory = $true)]                               # معامل إلزامي
    [ValidateSet("install", "lock-python", "dev", "build", "lint", "test", "typecheck", "format", "clean")]  # القيم المسموحة فقط
    [string]$Command                                             # اسم الأمر المطلوب تنفيذه
)
$ErrorActionPreference = "Stop"                                  # إيقاف فوري عند أول خطأ (اتساق مع سير التطوير)

switch ($Command) {                                              # توجيه الأمر إلى التنفيذ الموافق لـ Makefile

    "lock-python" {                                              # إعادة توليد أقفال اعتماديات Backend
        Push-Location apps/backend                               # الانتقال إلى مجلد تعريف Python
        & ".\.venv\Scripts\pip-compile.exe" --all-build-deps --allow-unsafe --strip-extras --output-file requirements.lock pyproject.toml # توليد قفل التشغيل من أدوات البيئة المحلية
        if ($LASTEXITCODE -ne 0) { Pop-Location; exit $LASTEXITCODE }  # إيقاف الإجراء عند فشل قفل التشغيل
        & ".\.venv\Scripts\pip-compile.exe" --all-build-deps --extra dev --allow-unsafe --strip-extras --output-file requirements-dev.lock pyproject.toml # توليد قفل التطوير من أدوات البيئة المحلية
        if ($LASTEXITCODE -ne 0) { Pop-Location; exit $LASTEXITCODE }  # إيقاف الإجراء عند فشل قفل التطوير
        Pop-Location                                               # العودة إلى مجلد المشروع
    }                                                              # نهاية lock-python

    "install" {                                                  # تثبيت اعتماديات Monorepo ثم الـ Backend
        pnpm install                                             # اعتماديات JS/TS عبر pnpm (أوامر الجذر الموحدة)
        if ($LASTEXITCODE -ne 0) { throw "فشل تثبيت اعتماديات pnpm" } # إيقاف الأمر عند فشل تثبيت الواجهة
        $pythonCommand = (Get-Command "python" -ErrorAction Stop).Source # حفظ مفسر Python الأساسي للتثبيت الموجّه
        Push-Location apps/backend                               # الانتقال لمجلد الـ Backend
        try {                                                     # ضمان العودة إلى الجذر حتى عند فشل تثبيت Backend
            if (-not (Test-Path ".venv\pyvenv.cfg")) {           # إنشاء البيئة عند عدم وجودها فقط
                & $pythonCommand -m venv --without-pip .venv      # إنشاء بيئة لا تعتمد على ensurepip
                if ($LASTEXITCODE -ne 0) { throw "فشل إنشاء بيئة Python الافتراضية" } # إيقاف الأمر عند فشل إنشاء البيئة
            }                                                     # نهاية فحص وجود البيئة
            & $pythonCommand -m pip --python .venv install -r requirements-dev.lock # تثبيت القفل داخل البيئة المعزولة
            if ($LASTEXITCODE -ne 0) { throw "فشل تثبيت قفل Backend" } # إيقاف الأمر عند فشل الاعتماديات
            & $pythonCommand -m pip --python .venv install --no-build-isolation --no-deps -e . # تثبيت الحزمة المحلية دون حل جديد
            if ($LASTEXITCODE -ne 0) { throw "فشل تثبيت حزمة Backend" } # إيقاف الأمر عند فشل الحزمة المحلية
        } finally {                                               # بدء التنظيف المضمون لموضع العمل
            Pop-Location                                         # العودة إلى جذر المستودع
        }                                                         # نهاية التنظيف المضمون
    }                                                            # نهاية install

    "dev" {                                                      # تشغيل وضع التطوير عبر Turborepo
        pnpm run dev                                             # نفس أمر الجذر الموحد
        if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }           # إعادة رمز فشل تشغيل الواجهة
    }                                                            # نهاية dev

    "build" {                                                    # بناء إنتاجي منسق
        pnpm run build                                           # نفس أمر الجذر الموحد
        if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }           # إعادة رمز فشل البناء
    }                                                            # نهاية build

    "lint" {                                                     # فحص الجودة: ESLint ثم Ruff
        pnpm run lint                                            # ESLint عبر Turborepo (الحزم التي تعرف المهمة)
        if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }           # عدم متابعة فحص Backend بعد فشل الواجهة
        Push-Location apps/backend                               # الدخول للـ Backend
        try {                                                     # ضمان العودة للجذر بعد فحص Backend
            & ".\.venv\Scripts\ruff.exe" check .                 # فحص جودة Python من البيئة المحلية
            if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }       # إعادة رمز فشل Ruff
        } finally {                                               # بدء التنظيف المضمون لموضع العمل
            Pop-Location                                         # العودة للجذر
        }                                                         # نهاية التنظيف المضمون
    }                                                            # نهاية lint

    "test" {                                                     # اختبارات الوحدة للـ Backend
        Push-Location apps/backend                               # الدخول للـ Backend (Python مستقل عن pnpm — REP-005)
        try {                                                     # ضمان العودة للجذر بعد الاختبارات
            & ".\.venv\Scripts\python.exe" -m pytest tests/unit -q # تشغيل اختبارات Python من البيئة المحلية
            if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }       # إعادة رمز فشل الاختبارات
        } finally {                                               # بدء التنظيف المضمون لموضع العمل
            Pop-Location                                         # العودة للجذر
        }                                                         # نهاية التنظيف المضمون
    }                                                            # نهاية test

    "typecheck" {                                                # فحص أنواع TypeScript
        pnpm run typecheck                                       # عبر Turborepo لكل الحزم
        if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }           # إعادة رمز فشل فحص الأنواع
    }                                                            # نهاية typecheck

    "format" {                                                   # التنسيق الآلي الموحد
        pnpm run format                                          # prettier للـ JS/TS/JSON/YAML
        if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }           # عدم متابعة تنسيق Backend بعد فشل الواجهة
        Push-Location apps/backend                               # الدخول للـ Backend
        try {                                                     # ضمان العودة للجذر بعد التنسيق
            & ".\.venv\Scripts\ruff.exe" format .                # تنسيق Python عبر Ruff من البيئة المحلية
            if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }       # إعادة رمز فشل التنسيق
        } finally {                                               # بدء التنظيف المضمون لموضع العمل
            Pop-Location                                         # العودة للجذر
        }                                                         # نهاية التنظيف المضمون
    }                                                            # نهاية format

    "clean" {                                                    # تنظيف مخرجات البناء والذاكرة المؤقتة فقط
        Remove-Item -Recurse -Force -ErrorAction SilentlyContinue .turbo, apps\web\.next, apps\web\tsconfig.tsbuildinfo, coverage  # مخرجات البناء
        Get-ChildItem apps\backend -Recurse -Directory -Filter "__pycache__" | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue  # ذاكرة بايثون
    }                                                            # نهاية clean
}                                                                # نهاية التوجيه
Write-Host "✓ تم تنفيذ الأمر: $Command" -ForegroundColor Green   # رسالة نجاح موحدة
