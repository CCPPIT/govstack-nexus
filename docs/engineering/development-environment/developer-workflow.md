# معمارية سير عمل المطور (Developer Workflow)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية سير عمل المطور |
| **معرف الوثيقة** | MVB-PH11.1-DEA-010 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 (الأب معتمد ببوابة §26) |

## الغرض

توثيق معمارية سير عمل المطور (§13) بخطواته الخمس عشرة — **"يتم توثيق أوامر كل خطوة بعد فحص المستودع واعتماد Toolchain"** (§13 حرفياً) — والأوامر أدناه **مقتبسة من المصادر الحية** (package.json · Makefile · scripts/development/) حصراً — **لا نفترض أن جميع الأوامر موجودة** (عرف DEV-DEL-007).

## النطاق

الخطوات الخمس عشرة بمقابلة أوامرها الفعلية — بلا سكربت جديد ولا تعديل ملف قائم (§21).

## التفاصيل التقنية

### الخطوات الخمس عشرة (§13 حرفياً — بمقابلة الأوامر الحية)

| # | الخطوة الحرفية | الأمر الفعلي (المصدر الحي) |
|---|---|---|
| 1 | Clone Repository | `git clone <repo>` |
| 2 | Review Development Guide | قراءة [README](../../../README.md) + [CONTRIBUTING.md](../../../CONTRIBUTING.md) |
| 3 | Validate Toolchain | `node -v` (≥20.11) · `pnpm -v` (9.15.9) · `python --version` (≥3.12) — أو setup-dev.ps1 يفحصها آلياً |
| 4 | Install Dependencies | `pnpm install` + `cd apps/backend && pip install -e ".[dev]"` (Makefile install حرفياً) |
| 5 | Configure Local Environment | نسخ .env.example → .env وتعبئة القيم المطلوبة |
| 6 | Start Required Services | `pnpm run docker:up` أو dev-up.ps1 (اختياري — المسار الأصلي مشروع) |
| 7 | Run Frontend & Backend | `pnpm run dev` (turbo run dev) + `pnpm run backend:dev` (manage.py runserver 0.0.0.0:8000) |
| 8 | Execute Tests | `pnpm run test` + `pnpm run backend:test` (pytest tests/unit -q) |
| 9 | Run Quality Checks | `pnpm run validate:structure` + `pnpm run lint` + `pnpm run format:check` |
| 10 | Create Feature Branch | `git checkout -b feature/<scope>` (دليل CONTRIBUTING) |
| 11 | Commit Changes | **Conventional Commits** (عرف DEV-DEL-011) |
| 12 | Open Pull Request | PR إلى main/develop |
| 13 | CI Validation | ci.yml بثلاث مهام (structure · backend · frontend) — محفزات الفرعين |
| 14 | Code Review | مراجعة الزملاء وفق دليل المساهمة |
| 15 | Merge Approval | الدمج بعد CI الأخضر والمراجعة |

### واجهة الأوامر الموحدة

**Makefile (الخرج ROOT-011)** يجمع الأهداف: install · dev · build · lint · test · typecheck · format · format:check · clean · docker-up · docker-down — مع الحرفية الهيكلية: "GNU Make غير مثبت افتراضياً على Windows؛ **البديل الرسمي المتوافق: scripts/development/dev-commands.ps1** (PowerShell)" — وdev-commands.ps1 يوفر نفس الأوامر ببارامتر -Command.

### قواعد السير

1. لا خطوة تتجاوز بوابة سابقة (الاختبارات قبل الفروع — CI قبل الدمج).
2. خطافات pre-commit وسيلة مساعدة وليست بديلاً عن CI (§12 المرحلة 11 حرفياً).
3. كل أمر موثق بمصدره الحي — أي أمر بلا مصدر لا يدخل السير.

## الاعتماديات

[DEV-DEL-007 سير العمل المحلي](../devops/local-development-workflow.md) · [DEV-DEL-011 خطافات Git](../devops/git-hooks-commit-standards.md) · ADR-11114 (سير عمل المطور).

## معايير القبول

- **AC-10**: توثيق Developer Workflow — الخمس عشرة خطوة بمقابلة الأوامر الحية أعلاه.
- صفر سكربت جديد — package.json وMakefile والسكربتات الثلاثة كما هي (§21 حرفياً).

## المراجع

1. [معمارية بيئة التطوير](development-environment-architecture.md) — DEA-001 (الحوكمة التوثيقية).
2. [ADR-11114 Developer Workflow](../../decisions/ADR-11114-developer-workflow.md).
