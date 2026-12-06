# مواصفة جهاز المطور (Developer Workstation Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة جهاز المطور ومعايير محطة العمل |
| **معرف الوثيقة** | MVB-PH11-DEV-002 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11 |

## الغرض

تحديد متطلبات جهاز المطور **قبل بدء التنفيذ** (حرفياً §4) — بالأدوات العشرة وتكوين VS Code الهندسي العشري.

## النطاق

**الأدوات العشر المطلوبة حرفياً §4.1:** Visual Studio Code · Git · Node.js · pnpm · Python · مدير بيئات Python · عميل PostgreSQL · Docker Desktop عند اعتماد Docker · PowerShell · Browser Developer Tools — **تكوين VS Code العشري حرفياً §4.2:** الامتدادات الموصى بها · إعدادات مساحة العمل · قواعد التنسيق · اختيار مفسر Python · دعم TypeScript · تكامل ESLint · تكامل Prettier · تكامل Git · تكوين التصحيح · تكوين الطرفية.

## التفاصيل التقنية

**الحرفية الحاكمة §4.2: "لا ينبغي فرض إعدادات شخصية على جميع المطورين دون مبرر"** — **الأدلة الفعلية (فحص فعلي)**: [setup-dev.ps1](../../../scripts/development/setup-dev.ps1) يفحص الأدوات الإلزامية الأربع آلياً (node · pnpm · python · git — بعرض الإصدار) وينشئ .env من القالب ويثبت الاعتماديتين — [dev-up.ps1](../../../scripts/development/dev-up.ps1) و[dev-commands.ps1](../../../scripts/development/dev-commands.ps1) يوفران التشغيل والأوامر الموحدة — المتطلبات الموثقة ب[README](../../../README.md) (جدول المتطلبات الستة) — تكوين VS Code توثيقاً لا فرضاً (الدليل المقترح بامتداداته يصدر بقرار أدوات معتمد — D-43).

## الاعتماديات

[DEV-007](local-development-workflow.md) — الأوامر الفعلية · [DEV-004](runtime-version-policy.md) · [ADR-1102](../../decisions/ADR-1102-operating-system-support.md) · D-43.

## معايير القبول

- AC-02: متطلبات جهاز المطور محددة (العشرة + العشري + السكربتات الفعلية).
- الحالة: Proposed — Pending Approval (بوابة §26).

## المراجع

MVB-PH11 §4 · README (المتطلبات والبدء السريع) · D-43.
