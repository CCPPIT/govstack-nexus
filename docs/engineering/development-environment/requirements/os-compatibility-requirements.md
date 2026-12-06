# متطلبات توافق نظام التشغيل (Operating System Compatibility Requirements)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | متطلبات توافق نظام التشغيل |
| **معرف الوثيقة** | MVB-PH11.1.1-DERA-003 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.1 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

تحديد متطلبات توافق أنظمة التشغيل (§5) — **"يجب أن تكون تعليمات المشروع قابلة للتطبيق على بيئات المطورين المستهدفة"** — والهدف الحرفي: **"Windows Developer Experience مع قابلية تشغيل موثوقة على Linux عند الحاجة"**.

## النطاق

المتطلبات الثمانية بمطابقتها الفعلية والفجوات المسجلة — بلا إنشاء ملفات توافق جديدة (§26: Modifying Repository Files محظور حرفياً — ومنه لا إنشاء .gitattributes في هذه المرحلة).

## التفاصيل التقنية

### المتطلبات الثمانية (§5 حرفياً — بالأدلة الفعلية)

| المتطلب | الدليل الفعلي / الحالة |
|---|---|
| Windows Development Support | سكربتات PowerShell ×3 + Makefile ببديل dev-commands.ps1 الرسمي (ROOT-011) |
| Linux Runtime Compatibility | أدوات متعددة المنصات + **CI يعمل على Ubuntu فعلياً** (python 3.12 · node 20) — دليل جزئي حي |
| Path Compatibility | مسارات قياسية بفواصل / داخل scripts وCI — لا مسارات Windows-حصراً بملفات البناء |
| Environment Variable Compatibility | .env.example بصيغة KEY=VALUE عالمية + globalEnv بturbo.json |
| Shell Script Compatibility | **"يجب تجنب الاعتماد على أوامر Windows فقط داخل أدوات البناء والاختبار المشتركة"** (حرفياً) — الأدلة: package.json scripts بpuTTY-neutral (turbo/compose/pytest) وMakefile ببديل PowerShell موثق |
| File Permission Compatibility | لا سكربتات تعتمد أذونات Windows خاصة — pnpm/pip قياسية |
| Line Ending Consistency | .editorconfig: **end_of_line = lf** + insert_final_newline — و**فجوة مسجلة: .gitattributes غائب** (توحيد Git-مستوى) — إنشاؤه مستقبلي بقرار معتمد (§26) |
| Docker Compatibility | compose بحاويات Linux (alpine) — يعمل عبر Docker Desktop على Windows وعلى Linux أصلاً |

### قاعدة الواجهة المزدوجة

كل أمر موثق له مكافئان متكافئان: Makefile (المنصات ذات Make) وdev-commands.ps1 (Windows) — التكافؤ مراجَع دورياً (عرف DEA-010).

## الاعتماديات

[ADR-11103 توافق Linux](../../../decisions/ADR-11103-linux-compatibility-strategy.md) · [DERA-002 الجهاز](workstation-requirements.md) · [DEV-DEL-003 مصفوفة التوافق](../../devops/toolchain-compatibility-matrix.md).

## معايير القبول

- **AC-03**: تحليل Windows/Linux Compatibility — الثمانية أعلاه بالأدلة والفجوة المسجلة.
- صفر ملف توافق جديد منشأ (§26 حرفياً).

## المراجع

1. [DERS الوثيقة الأم](ders-development-environment-requirements.md).
2. [مصفوفة التوافق DEV-003](../../devops/toolchain-compatibility-matrix.md).
