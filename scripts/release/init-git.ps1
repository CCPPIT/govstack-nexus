# =====================================================================
# سكربت تهيئة مستودع Git ورفعه إلى GitHub — GOVSTACK NEXUS (REP-010)
# الاستخدام: powershell -ExecutionPolicy Bypass -File scripts/release/init-git.ps1 -RemoteUrl <رابط GitHub>
# =====================================================================
param(                                                           # معاملات السكربت
    [Parameter(Mandatory = $true)]                               # معامل إلزامي
    [string]$RemoteUrl                                           # رابط المستودع البعيد على GitHub
)
$ErrorActionPreference = "Stop"                                  # إيقاف فوري عند الأخطاء

git init                                                         # تهيئة سجل Git المحلي
git add .                                                        # إضافة كل الملفات (وفق .gitignore)
git commit -m "chore: Phase 10 — Repository & Monorepo Foundation (MVB-PH10)"  # الالتزام الأول الرسمي
git branch -M main                                               # تسمية الفرع الرئيسي main
git remote add origin $RemoteUrl                                 # ربط المستودع البعيد
git push -u origin main                                          # الرفع الأول للفرع الرئيسي
Write-Host "✓ تم تهيئة المستودع ورفعه إلى GitHub بنجاح" -ForegroundColor Green  # رسالة نجاح
