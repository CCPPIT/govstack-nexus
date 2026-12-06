# معمارية جهاز المطور (Workstation Architecture)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية جهاز المطور |
| **معرف الوثيقة** | MVB-PH11.1-DEA-002 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 (الأب معتمد ببوابة §26) |

## الغرض

تحديد معمارية جهاز المطور (§5): **"يتم اعتماد Windows كبيئة عمل مستهدفة وفق سياق التطوير الحالي، مع تصميم المشروع بحيث لا يعتمد على خصائص Windows وحدها"** (حرفياً §5.1).

## النطاق

شجرة مكونات الجهاز (§5.1 حرفياً) ومسؤولياته السبع وقواعد حمايته — دون تثبيت أي أداة (§21: "Installing Node.js or Python" محظورة حرفياً).

## التفاصيل التقنية

### شجرة مكونات الجهاز (§5.1 حرفياً)

```text
Developer Workstation
+-- Operating System: Windows
+-- Development Tools: Visual Studio Code · Git · PowerShell
+-- JavaScript Toolchain: Node.js · pnpm
+-- Python Toolchain: Python · Virtual Environment · Python Package Manager (Pending Decision)
+-- Database Tools: PostgreSQL Client
+-- Container Tools: Docker Desktop (if approved)
```

### مسؤوليات الجهاز (§5.2 حرفياً — سبع)

تحرير الكود · تشغيل أدوات التطوير · إدارة Git · تشغيل الاختبارات المحلية · الاتصال بخدمات التطوير المصرح بها · مراجعة السجلات والأخطاء · **تنفيذ أوامر المشروع الموثقة**.

### القاعدة الأمنية الحاكمة (§5.2 حرفياً)

**"لا ينبغي تخزين Production Credentials أو بيانات حكومية حساسة على جهاز المطور."** — والتحقق الفعلي: صفر أسرار بالمستودع و.env مجهول بـ.gitignore (أدلة [أساس الأسرار](../devops/secrets-management-specification.md)).

### الأدلة الفعلية من المستودع

سكربتات PowerShell الثلاثة (setup-dev.ps1 يفحص node/pnpm/python/git وينشئ .env ويثبت — dev-up.ps1 — dev-commands.ps1) · **Makefile ببديل Windows الرسمي** (التعليق الحرفي ROOT-011: "GNU Make غير مثبت افتراضياً على Windows؛ البديل الرسمي المتوافق: scripts/development/dev-commands.ps1") · .editorconfig موحد.

### توافق Linux (مرساة ADR-11103 — تقييم بلا تنفيذ)

التصميم **لا يعتمد على خصائص Windows وحدها**: الأدوات الأساسية متعددة المنصات (Node · Python · Git · Docker) والسكربتات PowerShell قابلة للتشغيل عبر PowerShell Core على Linux/macOS عند الحاجة المستقبلية المعتمدة — مسارات الملفات قياسية بفواصل / داخل الأوامر الموثقة — **أي تحقق فعلي لتوافق Linux لاحق يتطلب قراراً معتمداً أولاً** (بلا تنفيذ في هذه المرحلة — §21).

## الاعتماديات

[DEV-DEL-002 مواصفة الجهاز](../devops/workstation-specification.md) · [DEV-DEL-004 سياسة الإصدارات](../devops/runtime-version-policy.md) · ADR-11102 (دعم Windows) · ADR-11103 (توافق Linux).

## معايير القبول

- **AC-02**: تحديد مسؤوليات Workstation — البند السبعي أعلاه حرفياً.
- الجهاز بيئة تنفيذ حصراً — لا مخزن أسرار ولا مصدر إعدادات بلا توثيق (Configuration as Code — §2).

## المراجع

1. [معمارية بيئة التطوير](development-environment-architecture.md) — DEA-001.
2. [سجل قرارات هذه المرحلة](adr-register.md) — DEA-014.
