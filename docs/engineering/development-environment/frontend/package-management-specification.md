# مواصفة إدارة الحزم pnpm (Package Management Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة إدارة الحزم pnpm وحوكمة الاعتماديات |
| **معرف الوثيقة** | MVB-PH11.1.3-FE-003 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

معمارية إدارة الحزم (§6): **"سيكون pnpm مدير الحزم المقترح لمشاريع JavaScript وTypeScript داخل Monorepo"** — مسؤولياته الست وحوكمة الاعتماديات الثمانية والفئات الست.

## النطاق

التصميم — **بلا تثبيت pnpm أو اعتماديات** (§24 حرفياً) — والقائم: 9.15.9 مثبت-صراحة وlockfile حي.

## التفاصيل التقنية

### مسؤوليات pnpm (§6.1 حرفياً — ست بالأدلة)

| المسؤولية | الدليل الفعلي |
|---|---|
| Dependency Installation | pnpm install — setup-dev.ps1 يثبت |
| Workspace Management | pnpm-workspace.yaml (apps/* + packages/*) — 3 تطبيقات و9 حزم |
| Package Linking | workspace:* مراجع (6 حزم @nexus/* بweb) — الربط الصلب |
| Lockfile Management | pnpm-lock.yaml — 2946 سطراً |
| Dependency Resolution | حل المساكن المعلن |
| Reproducible Installation | **pnpm install --frozen-lockfile بCI** (حي) |

### حوكمة الاعتماديات (§6.2 حرفياً — ثمانية)

1. تجنب تثبيت الحزم غير الضرورية (الفعلي: web بست حزم workspace وثلاث معلنة — بلا زوائد).
2. مراجعة الحزم قبل اعتمادها (بوابات الإضافة الست — DERS-007 §9.3).
3. منع تكرار Dependencies دون مبرر (workspace linking يمنع التكرار بنيوياً).
4. تثبيت إصدارات قابلة لإعادة الإنتاج (القيود المعلنة + lockfile).
5. الاحتفاظ بملف Lockfile (2946 سطراً — ملتزم ومجمد).
6. مراجعة الحزم غير النشطة أو غير المدعومة (مراجعة دورية مستقبلية).
7. مراقبة Security Vulnerabilities (**فجوة CI مسجلة** — بقرار الأداة المعتمد).
8. عدم استخدام حزم غير موثوقة في بيئة الإنتاج (مراجعة ناشر/ترخيص/صيانة — عرف الحوكمة).

### فئات الاعتماديات (§6.3 حرفياً — بالحالة الفعلية)

| الفئة | الأمثلة الحرفية | الحالة الفعلية |
|---|---|---|
| Runtime Dependencies | React, Next.js | قائمة (react ^19 · next ^15.1) |
| Development Dependencies | ESLint, Prettier | قائمة (@nexus/eslint-config · prettier جذري) |
| Testing Dependencies | Vitest, Playwright | **vitest قائمة** (22 اختباراً) — Playwright مرشحة غير مثبتة |
| UI Dependencies | UI Component Libraries | @nexus/ui + @nexus/design-system قائمتان |
| Validation Dependencies | Zod | **مرشحة غير مثبتة** (ADR-1131 قرارات الواجهة) |
| API Dependencies | OpenAPI Client Tools | @nexus/api-client قائمة (مصدر TS) |

## الاعتماديات

[ADR-1133 استراتيجية إصدار pnpm](../../../decisions/ADR-1133-pnpm-version-strategy.md) · [DERS-007 حوكمة الإضافة](../requirements/dependency-management-requirements.md) · [سياسة الاعتماديات DEV-DEL-006](../../devops/dependency-management-policy.md).

## معايير القبول

- **AC-03**: Package Manager Strategy is Defined — المسؤوليات والحوكمة والفئات أعلاه بحالة القائم والمرشح.
- package.json وpnpm-lock.yaml كما هما — صفر حزمة جديدة (§24 حرفياً).

## المراجع

1. [مواصفة الواجهة FE-001](frontend-architecture-specification.md).
2. [ADR-1104 سلسلة أدوات الواجهة — pnpm@9.15.9 (المرحلة 11)](../../../decisions/ADR-1104-frontend-toolchain.md).
