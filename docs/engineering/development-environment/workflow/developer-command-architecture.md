# معمارية واجهة أوامر المطور — Developer Command Architecture

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | واجهة الأوامر (LDW-002 — الخرج LDW-D02 · §4 و§16) |
| **معرف الوثيقة** | MVB-PH11.1.8-LDW-002 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.8 — ضمن 11.1 |

## الغرض

توثيق واجهة الأوامر المقترحة (§4) وتكامل Monorepo (§16) — بالحرفية: **"هذه أسماء منطقية مقترحة، وليست أوامر موجودة حالياً"** و**"يجب ألا تعتمد جميع العمليات على أوامر معقدة أو تفاصيل تشغيل داخلية"** — بجرد فعلي للواجهة القائمة (ROOT-011).

## النطاق

الأوامر العشر المقترحة · الواجهة القائمة · مسؤوليات Workspaces.

## التفاصيل التقنية

### 1) الأوامر العشر المقترحة (§4.2 — بالحرفية)

dev:check (فحص البيئة) · dev:setup (تجهيز بيئة التطوير) · dev:start (تشغيل الخدمات) · dev:stop (إيقاف الخدمات) · dev:restart (إعادة التشغيل) · dev:status (عرض الحالة) · dev:logs (السجلات) · dev:doctor (تشخيص البيئة) · dev:test (الاختبارات) · dev:clean (تنظيف الملفات المؤقتة) — **"هذه أسماء منطقية مقترحة، وليست أوامر موجودة حالياً"** — تُنشأ بقرار تنفيذ معتمد (ADR-11186 — §24: لا تعديل Repository الآن).

### 2) الواجهة القائمة المجمدة (الجسد — ROOT-011)

| الواجهة | المحتوى الفعلي |
|---|---|
| Makefile | الأهداف: help · install · dev · build · lint · test · typecheck · format · format:check · clean · docker-up · docker-down — "البديل الرسمي المتوافق: scripts/development/dev-commands.ps1" |
| dev-commands.ps1 | ثمانية أوامر (ValidateSet: install · dev · build · lint · test · typecheck · format · clean) + `$ErrorActionPreference = "Stop"` + exit 1 |
| dev-up.ps1 | ثلاث خطوات: البنية التحتية → الترحيلات → خوادم التطوير |
| setup-dev.ps1 | فحص الأدوات (node · pnpm · python · git) + ملف البيئة |

الاقتران المعماري: dev:check≈setup-dev فحص الأدوات · dev:setup≈setup-dev الكامل · dev:start≈dev-up · dev:clean≈Makefile clean — والتمديد بقرار (لا استبدال).

### 3) مسؤوليات Workspaces (§16.1 — بالجسد الفعلي)

apps/web (Frontend Development) · apps/docs-site (Documentation Development — قائم فعلياً) · apps/backend (Django Development — مسار الفعلي خلف apps/) · packages/ui وshared-types وapi-contracts من التسع (Shared UI · API Contract Validation) · infrastructure (Local Environment Management — docker/) · scripts (Developer Automation — development/) — والحرفية الحاكمة: **"يجب عدم الخلط بين pnpm Workspace الخاص بـ JavaScript/TypeScript وبين إدارة اعتماديات Python"** (القاعدة 6/7 من REP-005 — Makefile test ببايثون مستقل حرفياً).

### 4) الاستراتيجية المستهدفة

الأوامر العشر واجهة أعلى فوق ROOT-011 القائم (تشير للأهداف لا تعيد اختراعها) — وتنفيذها: Makefile أهداف جديدة + ps1 ValidateSet موسع — بقرار معتمد بعد البوابة — وWindows-أولاً (PowerShell الواجهة الأساسية — Make بلا تثبيت افتراضي).

## الاعتماديات

[local-development-workflow.md](local-development-workflow.md) · [powershell-automation-specification.md](powershell-automation-specification.md) — LDW-011 · قرار ADR-11186/11196.

## معايير القبول

AC-02 (تحديد واجهة أوامر موحدة) — العشر بالحرفية والجسد القائم · AC-15 (ربط Workflow مع Monorepo) — §16 بالمسؤوليات.

## المراجع

- [../docker-architecture.md](../docker-architecture.md) — ROOT-011 الأم · [../../../../Makefile](../../../../Makefile) — الجسد.
