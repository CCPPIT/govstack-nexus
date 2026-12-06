# مواصفة تنسيق البناء والمهام (Build Orchestration Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة تنسيق البناء والمهام عبر Turborepo — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.3-DOC-08 |
| **الخرج المرتبط** | WS-008 — Build Orchestration Specification |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.3 — هندسة الـ Workspace |

## الغرض

تعريف منظومة تنسيق المهام عبر Turborepo داخل JS/TS Workspace: المهام السبع، اعتمادياتها، الكاش، المخرجات، وقواعد التنفيذ — مع توضيح ما خارج نطاق Turborepo عمداً.

## النطاق

- **يشمل:** turbo.json وسكربتات الجذر وقواعد التنفيذ والكاش.
- **لا يشمل:** Python وDocker وMakefile (خارج مسؤولية Turborepo — قاعدة REP-005).

## التفاصيل التقنية

### 1) المهام السبع الرئيسية وحالتها في turbo.json

| المهمة | الغرض (§10) | التهيئة الفعلية | الكاش |
|---|---|---|---|
| build | بناء التطبيقات والحزم | dependsOn `^build` + outputs `.next/**` و`dist/**` | ✅ مفعّل |
| dev | بيئة التطوير | persistent + بلا كاش | ❌ صحيح |
| lint | فحص جودة الكود | dependsOn `[]` — تنفذ في الحزم التي تعرفها فقط | ❌ (تحليل لحظي) |
| typecheck | فحص TypeScript | dependsOn `^build` | ✅ |
| test | تشغيل الاختبارات | dependsOn `^build` — ينفذ في الحزم التي تعرفها (utilities/i18n حالياً) | ✅ |
| format | التنسيق الآلي | على مستوى الجذر مباشرة (prettier) — **ليست مهمة رسم بياني** (قرار موثق 10.2) | ❌ |
| format:check | فحص الالتزام بالتنسيق | dependsOn `[]` + `outputs: []` | ❌ صحيح (لا مخرجات تخزن) |

### 2) قواعد التنفيذ الست (§10)

1. تحديد Task Dependencies صراحة (`^build` قبل build/typecheck/test).
2. تفعيل Caching عند ملاءمته (بناء/فحص أنواع/اختبارات) وليس دائماً (dev/format لحظية).
3. تعريف Outputs بدقة (`.next/**` بلا `.next/cache`) — لا تخزين نتائج مهام تعتمد مدخلات غير ممثلة (globalEnv: NODE_ENV).
4. **عدم تشغيل مهام غير موجودة في Package** — Turborepo يتجاهل الحزم بلا سكربت مطابق (lint/test حزم مختارة).
5. Parallel Execution التلقائي للمهام المستقلة (افتراضي Turborepo).
6. **نجاح Build ليس دليلاً كافياً على صحة النظام** — البوابات الكاملة: lint + typecheck + test + format:check + فحوصات Backend (CI الثلاثي).

### 3) ما خارج Turborepo عمداً (توثيق انحراف مقصود)

| المهمة | أين تُدار | السبب |
|---|---|---|
| clean (إزالة مخرجات البناء) | Makefile + dev-commands.ps1 (الجذر) | أوامر تعتمد نظام التشغيل (rm/find مقابل PowerShell) — §13 خطة 10.2 |
| format / ruff format | سكربتات الجذر المباشرة | تجاوز رسم Graph غير ضروري لمهمة كود واحد |
| كل مهام Python | pip/pytest/ruff مباشرة | قاعدة REP-005 الرابعة والسادسة |
| Docker Compose | أوامر مباشرة | بنية تشغيل لا بناء حزم |

### 4) خطة التحسين المؤجلة

فلاتر Turborepo لتشغيل المهام على المتغير فقط في CI (`--filter=...[origin/main]`) — تُفعّل مع نضوج خط CI (مرحلة CI المتقدمة).

## الاعتماديات

- [../repository/workspace-strategy.md](../repository/workspace-strategy.md) (REP-005) · [../repository/root-configuration-files.md شرح turbo](../repository/../root-configuration-files.md).
- `turbo.json` · `package.json` (الجذر).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| AC-08 | المهام السبع بتهيئتها الفعلية + القواعد الست + الانحرافات الموثقة |

## المراجع

1. خطة MVB-PH10.3 (§10).
2. [../../validation/phase-10.3-validation-report.md](../../validation/phase-10.3-validation-report.md).
