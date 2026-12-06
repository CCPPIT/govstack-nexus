# =====================================================================
# سكربت تجهيز بيئة التطوير على Windows (PowerShell) — GOVSTACK NEXUS
# الاستخدام من جذر المستودع: powershell -ExecutionPolicy Bypass -File scripts/development/setup-dev.ps1
# =====================================================================
$ErrorActionPreference = "Stop"                                  # إيقاف السكربت فوراً عند أي خطأ
$pythonCommand = (Get-Command "python" -ErrorAction Stop).Source # حفظ مفسر Python الأساسي لتثبيت الحزم في البيئة المعزولة
Write-Host "=== تجهيز بيئة التطوير GOVSTACK NEXUS ===" -ForegroundColor Cyan  # رسالة البداية

# ---------- فحص الأدوات المطلوبة ----------
$tools = @("node", "pnpm", "python", "git")                      # قائمة الأدوات الإلزامية
foreach ($tool in $tools) {                                      # المرور على كل أداة
    if (-not (Get-Command $tool -ErrorAction SilentlyContinue)) { # فحص توفر الأداة في PATH
        Write-Host "خطأ: الأداة '$tool' غير مثبتة أو غير موجودة في PATH" -ForegroundColor Red  # رسالة خطأ
        exit 1                                                   # إنهاء السكربت برمز فشل
    }                                                            # نهاية الفحص
    $version = & $tool --version 2>$null | Select-Object -First 1 # جلب إصدار الأداة للتوثيق
    Write-Host "✓ $tool : $version" -ForegroundColor Green       # عرض الأداة وإصدارها
}                                                                # نهاية الحلقة

# ---------- ملف البيئة ----------
if (-not (Test-Path ".env")) {                                   # فحص وجود ملف البيئة المحلي
    Copy-Item ".env.example" ".env"                              # إنشاء .env من القالب الرسمي
    Write-Host "✓ تم إنشاء .env من القالب — عدّل القيم الحساسة" -ForegroundColor Yellow  # تنبيه التعديل
} else {                                                         # الملف موجود مسبقاً
    Write-Host "✓ ملف .env موجود مسبقاً" -ForegroundColor Green  # تجاوز الخطوة
}                                                                # نهاية الفحص

# ---------- اعتماديات Frontend ----------
Write-Host "=== تثبيت اعتماديات Monorepo (pnpm) ==="             # عنوان القسم
pnpm install                                                     # تثبيت اعتماديات كل الحزم والتطبيقات
if ($LASTEXITCODE -ne 0) { throw "فشل تثبيت اعتماديات pnpm" }   # إيقاف الإعداد عند فشل تثبيت الواجهة

# ---------- بيئة Python للـ Backend ----------
Write-Host "=== إنشاء بيئة Python الافتراضية ==="                # عنوان القسم
Push-Location apps/backend                                       # الانتقال لمجلد الـ Backend
if (-not (Test-Path ".venv\pyvenv.cfg")) {                       # إنشاء البيئة فقط عند عدم وجود بيئة سابقة
    & $pythonCommand -m venv --without-pip .venv                  # إنشاء بيئة معزولة دون الاعتماد على ensurepip
    if ($LASTEXITCODE -ne 0) { Pop-Location; throw "فشل إنشاء بيئة Python الافتراضية" } # إيقاف الإعداد عند فشل إنشاء البيئة
}                                                                # نهاية فحص وجود البيئة
& $pythonCommand -m pip --python .venv install -r requirements-dev.lock # تثبيت القفل داخل البيئة باستخدام pip الأساسي
if ($LASTEXITCODE -ne 0) { Pop-Location; throw "فشل تثبيت قفل Backend" } # إيقاف الإعداد عند فشل الاعتماديات
& $pythonCommand -m pip --python .venv install --no-build-isolation --no-deps -e . # تثبيت الحزمة المحلية داخل البيئة دون إعادة حل اعتمادياتها
if ($LASTEXITCODE -ne 0) { Pop-Location; throw "فشل تثبيت حزمة Backend" } # إيقاف الإعداد عند فشل الحزمة المحلية
Pop-Location                                                     # العودة للجذر

Write-Host "=== اكتملت التجهيزات بنجاح ===" -ForegroundColor Green  # رسالة النهاية
Write-Host "التالي: docker compose -f infrastructure/docker/docker-compose.yml up -d ثم pnpm dev"  # الخطوة التالية
