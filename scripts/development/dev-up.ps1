# =====================================================================
# سكربت تشغيل بيئة التطوير الكاملة (PowerShell) — GOVSTACK NEXUS
# يشغّل: PostgreSQL + Redis عبر Docker ثم الترحيلات ثم خادمي Frontend/Backend
# =====================================================================
$ErrorActionPreference = "Stop"                                  # إيقاف فوري عند الأخطاء
Write-Host "=== تشغيل بيئة التطوير GOVSTACK NEXUS ===" -ForegroundColor Cyan  # رسالة البداية

Write-Host "[1/3] تشغيل خدمات البنية التحتية (PostgreSQL + Redis)..."  # خطوة 1
docker compose -f infrastructure/docker/docker-compose.yml up -d postgres redis  # تشغيل الخدمتين فقط

Write-Host "[2/3] تطبيق ترحيلات قاعدة البيانات..."               # خطوة 2
Push-Location apps/backend                                       # الدخول لمجلد Backend
& .\.venv\Scripts\python.exe manage.py migrate                   # تطبيق الترحيلات
Pop-Location                                                     # العودة للجذر

Write-Host "[3/3] تشغيل خوادم التطوير عبر Turborepo..."          # خطوة 3
pnpm dev                                                          # تشغيل تطبيق الويب (أضف أوامر Backend يدوياً حالياً)
