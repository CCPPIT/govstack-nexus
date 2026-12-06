# استراتيجية اعتماديات JavaScript — JavaScript Dependency Strategy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | استراتيجية JavaScript (DEP-002 — الخرج DEP-D02 · §5) |
| **معرف الوثيقة** | MVB-PH11.1.10-DEP-002 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## الغرض

توثيق استراتيجية pnpm (§5) — المسؤوليات الثمانية والنطاقات الخمسة والفئات — بالحرفيتين: **"هذا الهيكل مقترح، ويخضع لمراجعة Repository الفعلي"** و**"هذه أمثلة أولية وليست قائمة اعتماديات نهائية"** — بجرد فعلي للمنظومة القائمة.

## النطاق

المسؤوليات · الهيكل · النطاقات · الفئات · الإصدارات · سياسة التثبيت.

## التفاصيل التقنية

### 1) الأداة المقترحة والجسد المعتمد

**Proposed Technology: pnpm** — والجسد معتمد سلفاً بقرار REP-005: `packageManager: "pnpm@9.15.9"` بpackage.json الجذري + engines `node >=20.11.0` + pnpm-workspace.yaml (apps/* · packages/* — و"docs-site لاحقاً" بالتعليق الحرفي) — والمسؤوليات الثمانية (Install · Remove · Update · Manage Workspace · Resolve Versions · Generate Lockfile · Validate Tree · Reproducible) يوفيها pnpm القائم فعلاً (قفل 2946 سطراً lockfileVersion '9.0').

### 2) الهيكل المقترح مقابل الفعلي (§5.2)

المقترح: package.json · pnpm-workspace.yaml · pnpm-lock.yaml · .npmrc · turbo.json + apps + packages — **"هذا الهيكل مقترح، ويخضع لمراجعة Repository الفعلي"** — والفعلي مطابق زائداً: **11 package.json** حقيقياً (الجذر + apps/web @nexus/web + packages ×9 @nexus) + .next artifacts خارج الجرد — وتوثيق كل ملف بالقرارات السلفية (ROOT-010 للـ.npmrc: engine-strict=true · auto-install-peers=true · prefer-frozen-lockfile=true — "لا إعدادات غير مفهومة ولا تعطيل فحوصات الأمان").

### 3) نطاقات الاعتماديات (§5.3 — الخمسة)

Root Dependencies (أدوات المستودع المشتركة — root devDeps: turbo ^2.3.3 · prettier ^3.4.2 · vitest ^3.0.0) · Application Dependencies (web: next · react · react-dom) · Shared Package Dependencies (ui → design-system/utilities) · Development Dependencies (typescript · eslint · tailwindcss) · Workspace Dependencies (الربط الداخلي @nexus/*) — والحرفية: **"يجب تجنب وضع جميع المكتبات في Root `package.json` دون حاجة"** — والجسد يطبقها: الجذر بثلاث أدوات مشتركة فقط.

### 4) الفئات (§5.4 — بالحرفية)

أمثلة Frontend Runtime المرشحة (next · react · react-dom · zod · @tanstack/react-query · zustand · i18next) مقابل **الجسد المنفذ**: next/react/react-dom فعلاً بweb — وzod وreact-query وzustand **ليست مثبتة** (بلا حاجة معتمدة — §26) — و**"هذه أمثلة أولية وليست قائمة اعتماديات نهائية"** — وDevelopment (typescript · eslint · prettier · vitest · playwright · tailwindcss): المنفذ typescript/eslint/tailwindcss/prettier/vitest بلا playwright.

### 5) إدارة الإصدارات (§5.5 — الاستراتيجيات الأربع)

Exact Pinning · Semver Range · Lockfile Resolution · Controlled Updates — والتمييز الحرفي بين Version Range بpackage.json (^2.3.3 نمطاً) والنسخ الفعلية المحسومة بالقفل — والجسد: نطاقات semver بالمفاصل + حسم كامل بالقفل.

### 6) سياسة التثبيت (§5.6 — الخمس) مقابل الجسد

| القاعدة | الحالة |
|---|---|
| استخدام Lockfile | منفذ — pnpm-lock.yaml معتمد (REP-006) |
| `pnpm install --frozen-lockfile` في CI | منفذ حرفياً — ci.yml "تثبيت من القفل (REP-006 قاعدة 6)" |
| مراجعة تغييرات Lockfile | قاعدة تغيير — لا تغييرات الآن (§26) |
| منع تعديل Lockfile يدوياً | منفذ — أداة pnpm حصراً + format يستثني "!**/pnpm-lock.yaml" |
| عدم اختلافات غير مبررة dev/CI | منفذ — prefer-frozen-lockfile=true + engine-strict |
| مراجعة Workspace Dependencies | منفذ — @nexus/* موثقة بسلاسل السلف |

## الاعتماديات

[package-manager-evaluation.md](package-manager-evaluation.md) — DEP-004 · [lockfile-governance-policy.md](lockfile-governance-policy.md) — DEP-006 · [internal-package-governance.md](internal-package-governance.md) — DEP-014.

## معايير القبول

AC-02 (تحديد استراتيجية JavaScript Dependencies) — المسؤوليات والنطاقات والسياسة بالجسد.

## المراجع

- [../../../../package.json](../../../../package.json) — packageManager pnpm@9.15.9 · [../../../../.npmrc](../../../../.npmrc) — ROOT-010 · [../architecture/repository/repository-decisions.md](../../../architecture/repository/repository-decisions.md) — REP-005/006.
