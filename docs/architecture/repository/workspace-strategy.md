# مواصفة استراتيجية الـ Monorepo Workspace (Workspace Strategy)

> **ترويسة الوثيقة — وفق معايير التوثيق الرسمية (MVB-PH10.1-DOC-07)**

| الحقل             | القيمة                                                  |
| ----------------- | ------------------------------------------------------- |
| **عنوان الوثيقة** | مواصفة استراتيجية الـ Workspace الموحد — GOVSTACK NEXUS |
| **معرف الوثيقة**  | MVB-PH10.1-DOC-05                                       |
| **الخرج المرتبط** | REP-005 — Monorepo Workspace Strategy                   |
| **الإصدار**       | 1.0                                                     |
| **الحالة**        | Proposed — مقترحة للاعتماد الرسمي                       |
| **المالك**        | مالك المنتج / قائد هندسة المستودع                       |
| **تاريخ الإنشاء** | 2026-12-04                                              |
| **آخر تحديث**     | 2026-12-04                                              |
| **المرحلة**       | MVB-PH10.1 — تخطيط المستودع ومعايير الهندسة             |

## الغرض

اعتماد Workspace موحد باستخدام pnpm وTurborepo لإدارة تطبيقات JavaScript وTypeScript، وتحديد مسؤوليات كل أداة، وحدود الـ Workspace، والقواعد الهندسية الحاكمة لعلاقات الحزم — مع استقلالية كاملة لاعتماديات Python عن منظومة pnpm.

## النطاق

- **يشمل:** مسؤوليات الأدوات الست، حدود الـ Workspace، القواعد الهندسية السبع، اتجاهات الاعتماديات المسموحة، ومصفوفة إدارة المهام.
- **لا يشمل:** سياسة اختيار الاعتماديات نفسها (REP-006) أو إعدادات التسليم الفعلية (المرحلة 10.2+).

## التفاصيل التقنية

### 1) مسؤوليات أدوات الـ Workspace

| الأداة     | المسؤولية                                                                            |
| ---------- | ------------------------------------------------------------------------------------ |
| pnpm       | إدارة الحزم (Package Management) والربط المحلي workspace:*                           |
| Turborepo  | تنسيق المهام (Task Orchestration): build / dev / typecheck / test                    |
| TypeScript | الفحص الساكن للأنواع (إعدادات موحدة عبر @nexus/typescript-config)                    |
| ESLint     | جودة الكود (إعدادات موحدة عبر @nexus/eslint-config)                                  |
| Prettier   | تنسيق الكود الموحد — **غير منفذ بعد** (قرار مؤجل D-03، يتطلب سجل اعتماد وفق REP-006) |
| Git        | إدارة الإصدارات (سير العمل وفق REP-004)                                              |

### 2) حدود الـ Workspace

```
govstack-nexus/
├── apps/
│   └── web/                    # تطبيق الويب المتعدد البوابات (JS/TS Workspace)
├── packages/
│   ├── ui/                     # مكونات الواجهة المشتركة
│   ├── design-system/          # رموز التصميم
│   ├── api-client/             # عميل HTTP الموحد
│   ├── api-contracts/          # عقود OpenAPI
│   ├── shared-types/           # الأنواع المشتركة
│   └── utilities/              # الأدوات المساعدة
└── apps/backend/               # [حد ملكية backend/ وفق C-01] — Python مستقل عن pnpm
    └── pyproject.toml
```

> **ملاحظة C-01:** خطة 10.1 تُظهر `backend/` مجلداً أعلى؛ الموضع الفيزيائي المعتمد `apps/backend/` (انظر مواصفة المعمارية REP-001). الـ JS/TS Workspace يشمل `apps/*` و`packages/*` حصراً.

### 3) القواعد الهندسية السبع الإلزامية

1. **كل تطبيق مستقل في مسؤولياته** — لا تداخل وظيفي بين التطبيقات.
2. **الحزم المشتركة لا تعتمد على تطبيقات المستخدمين** — اتجاه اعتماد واحد فقط (§5).
3. **يمنع إنشاء Circular Dependencies** بين أي حزمتين — فحص مراجعة إلزامي.
4. **لا Business Logic داخل Shared Packages بشكل عشوائي** — المنطق المشترك ينتقل إلى حزمة بعد مراجعة معمارية موثقة فقط.
5. **تحديد Dependencies لكل Package بصورة صريحة** — في package.json لكل حزمة (لا اعتماديات ضمنية عبر node_modules المشترك).
6. **لا يُستخدم Turborepo لإدارة Python Dependencies** — tasks للـ Python خارج turbo.json.
7. **الـ Backend (Python) يُدار بصورة مستقلة عن pnpm** — عبر pyproject.toml + بيئة افتراضية venv.

### 4) اتجاه الاعتماديات المسموح (Dependency Direction)

```
apps/web ──► packages/* ──► (لا شيء — الحزم واجهات مستقلة)
    │
    └──► @nexus/api-client ──► @nexus/shared-types
    └──► @nexus/i18n ──► @nexus/shared-types

apps/backend ──► (منظومة Python مستقلة: Django + Celery + ...)
```

قاعدة الاختبار الحاسمة: **أي حزمة في `packages/` يجب أن تبني بنجاح دون وجود أي تطبيق في `apps/`** — وهذا ما يمنع التسرب العكسي للتطبيقيات داخل الحزم المشتركة.

### 5) مصفوفة إدارة المهام (ما يديره Turborepo وما لا يديره)

| المهمة                                 | الأداة                   | ملاحظة                           |
| -------------------------------------- | ------------------------ | -------------------------------- |
| build / dev / typecheck / test (JS/TS) | Turborepo عبر turbo.json | كاش مخرجات + تنفيذ موازٍ          |
| اعتماديات JS/TS                        | pnpm install             | ملف قفل pnpm-lock.yaml يُلتزم     |
| اعتماديات Python                       | pip install -e ".[dev]"  | pyproject.toml حصراً              |
| اختبارات Python                        | pytest مباشرة            | خارج turbo.json عمداً (القاعدة 6) |
| فحص Python                             | ruff مباشرة              | خارج turbo.json عمداً             |
| البنية التحتية                         | docker compose مباشرة    | خارج turbo.json عمداً             |

### 6) حالة التنفيذ الحالية مقابل المواصفة

| المكوّن                   | حالة التنفيذ (من المرحلة 10)                                  | ملاحظة                                                    |
| ------------------------ | ------------------------------------------------------------- | --------------------------------------------------------- |
| pnpm + workspace linking | ✅ منفذ (Scope: all 11 workspace projects)                    | packageManager مثبت بالإصدار                              |
| Turborepo                | ✅ منفذ (turbo.json بمهام build/dev/typecheck/test)           | —                                                         |
| TypeScript موحد          | ✅ منفذ (@nexus/typescript-config: base/react-library/nextjs) | —                                                         |
| ESLint موحد              | ✅ منفذ (@nexus/eslint-config بأسلوب Flat Config)             | —                                                         |
| Prettier                 | ❌ غير منفذ                                                   | قرار مؤجل D-03 — يتطلب سجل اعتماد وفق REP-006 قبل الإضافة |

## الاعتماديات

- REP-001 (حدود الملكية + تسوية C-01) · REP-006 (سياسة إضافة Prettier).
- `pnpm-workspace.yaml` · `turbo.json` · `packages/typescript-config/` · `packages/eslint-config/`.
- ADR-0001 (Monorepo) — [../../decisions/ADR-0001-monorepo-strategy.md](../../decisions/ADR-0001-monorepo-strategy.md).

## معايير القبول المرتبطة

| المعيار                          | كيف تحققه هذه الوثيقة                                    |
| -------------------------------- | -------------------------------------------------------- |
| AC-05 — اعتماد Monorepo Strategy | الأدوات الست + الحدود + القواعد السبع + اتجاهات الاعتماد |

## المراجع

1. وثيقة خطة MVB-PH10.1 (القسم 7).
2. [repository-decisions.md](repository-decisions.md) — القرارات المؤجلة D-03/D-06.
3. [../repository-structure.md](../repository-structure.md).
