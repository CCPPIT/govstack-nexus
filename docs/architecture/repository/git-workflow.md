# مواصفة سير عمل Git والتفرع (Git Workflow & Branching Strategy)

> **ترويسة الوثيقة — وفق معايير التوثيق الرسمية (MVB-PH10.1-DOC-07)**

| الحقل             | القيمة                                              |
| ----------------- | --------------------------------------------------- |
| **عنوان الوثيقة** | مواصفة سير عمل Git والتفرع الرسمية — GOVSTACK NEXUS |
| **معرف الوثيقة**  | MVB-PH10.1-DOC-04                                   |
| **الخرج المرتبط** | REP-004 — Git Workflow Specification                |
| **الإصدار**       | 1.0                                                 |
| **الحالة**        | Proposed — مقترحة للاعتماد الرسمي                   |
| **المالك**        | مالك المنتج / قائد هندسة المستودع                   |
| **تاريخ الإنشاء** | 2026-12-04                                          |
| **آخر تحديث**     | 2026-12-04                                          |
| **المرحلة**       | MVB-PH10.1 — تخطيط المستودع ومعايير الهندسة         |

## الغرض

اعتماد استراتيجية تفرع ودمج موحدة ("Git Flow مبسط") تناسب فريقاً هندسياً يعمل على Monorepo، مع معيار موحد لرسائل الالتزام وسياسات حماية صارمة للفروع الرئيسية.

## النطاق

- **يشمل:** معمارية الفروع، اصطلاح التسمية، معيار رسائل الالتزام (Conventional Commits)، سياسات Git، وبوابات الجودة قبل الدمج.
- **لا يشمل:** تسمية ملفات الكود (REP-003) أو إعدادات الاستضافة الفعلية (تُنفذ عند رفع المستودع — قرار مؤجل D-08).

## التفاصيل التقنية

### 1) الاستراتيجية المعتمدة: Git Flow مبسط

```
main ─────────────────┬────────────────────► (الإنتاج + الوسوم)
   │                  │
   └── develop ───────┼───────────────────► (التكامل المستمر للتطوير)
         │            │
         ├── feature/identity-access
         ├── feature/building-block-catalog
         ├── feature/service-composer
         │
         ├── fix/api-validation
         └── refactor/domain-boundaries
   │
   ├── release/v1.0.0 ──────────────────► (تثبيت إصدار وإختبارات قبول)
   └── hotfix/security-patch ───────────► (إصلاح عاجل مباشر على main)
```

**تسوية التعارض C-04:** اعتماد Git Flow المبسط هنا **يجتاز** قرار Trunk-based السابق في سجل التنفيذ (adr-0010 — حُدّث للاتساق)، لأن الخطة تدعم فرعاً `develop` وفرعاً `release/*` صراحةً — وهذا يناسب الحاجة لبيئة تكامل قبل الإصدارات الحكومية.

### 2) جدول تسمية الفروع

| نوع الفرع   | الاصطلاح    | المثال                        |
| ----------- | ----------- | ----------------------------- |
| الرئيسي     | `main`      | `main`                        |
| التطوير     | `develop`   | `develop`                     |
| ميزة        | `feature/`  | `feature/marketplace-catalog` |
| إصلاح عيب   | `fix/`      | `fix/authentication-error`    |
| إصلاح عاجل  | `hotfix/`   | `hotfix/security-patch`       |
| إعادة هيكلة | `refactor/` | `refactor/domain-boundaries`  |
| إصدار       | `release/`  | `release/v1.0.0`              |
| توثيق       | `docs/`     | `docs/repository-standards`   |

### 3) معيار رسائل الالتزام: Conventional Commits

| النوع       | الاستخدام                  | مثال                                     |
| ----------- | -------------------------- | ---------------------------------------- |
| `feat:`     | ميزة جديدة                 | `feat: add building block catalog`       |
| `fix:`      | إصلاح عيب                  | `fix: resolve authentication validation` |
| `docs:`     | توثيق                      | `docs: update repository architecture`   |
| `refactor:` | إعادة هيكلة دون تغيير سلوك | `refactor: improve domain boundaries`    |
| `test:`     | اختبارات                   | `test: add compatibility tests`          |
| `chore:`    | صيانة وإعدادات             | `chore: update dependencies`             |
| `build:`    | نظام البناء والاعتماديات   | `build: configure monorepo workspace`    |
| `ci:`       | خطوط التكامل المستمر       | `ci: add quality validation workflow`    |
| `security:` | تحسينات أمنية              | `security: improve access control`       |

**قواعد إضافية:** نطاق اختياري بين قوسين `feat(identity): ...` · وصف بصيغة الأمر · سطر واحد ≤ 72 محرفاً · مرجع قضية في الجسم عند وجودها · الالتزامات الذرية (التزام واحد = غرض واحد).

### 4) سياسات Git الإلزامية

1. **منع Push المباشر إلى `main`.**
2. استخدام **Pull Requests** لكل تغيير دون استثناء (بما فيها توثيق وإعدادات).
3. **مراجعة التغييرات قبل الدمج** — مراجعة واحدة إلزامية + مراجعة معمارية لما يمس `modules/` أو `packages/`.
4. تشغيل **Quality Checks قبل قبول PR** (بوابات CI الثلاثية أدناه).
5. **حماية الفروع الرئيسية** (`main` و`develop`) من الحذف وإعادة الكتابة.
6. **عدم رفع ملفات `.env` أو الأسرار** إطلاقاً (فحص CI آلي + REP-009).
7. **توثيق التغييرات المعمارية المؤثرة** في ADR + CHANGELOG قبل الدمج.

### 5) بوابات الجودة قبل قبول Pull Request

| البوابة       | الأمر                                                       | شرط النجاح       |
| ------------- | ----------------------------------------------------------- | ---------------- |
| هيكل المستودع | `python scripts/validation/validate-structure.py`           | صفر إخفاقات      |
| Backend       | `ruff check .` + `manage.py check` + `pytest tests/unit -q` | نظيف + ناجح      |
| Frontend      | `pnpm typecheck` + `pnpm --filter @nexus/web build`         | نظيف + بناء ناجح |

### 6) قائمة إعدادات GitHub المطلوبة عند الرفع (تنفيذ مؤجل — D-08)

1. تفعيل Branch Protection على `main` و`develop`: منع الـ push المباشر + إلزام PR قبل الدمج.
2. إلزام مراجعة اعتماد واحدة على الأقل (Require approvals ≥ 1).
3. إلزام نجاح فحوصات CI الثلاثية قبل السماح بالدمج (Require status checks).
4. منع Force Push والحذف للفروع المحمية.
5. تفعيل Secret Scanning (قرار مؤجل D-04 — انظر REP-009).
6. تحديث محفزات `ci.yml` لتشمل `develop` كفرع هدف للـ PR (تنفيذ في المرحلة 10.2 — مؤجل D-06).

## الاعتماديات

- REP-001 (الفرع الافتراضي main في جدول الهوية).
- `.github/workflows/ci.yml` (البوابات الفعلية) + `.github/PULL_REQUEST_TEMPLATE.md`.
- [dependency-policy.md](dependency-policy.md) — قاعدة Lockfiles ضمن بوابة الاعتماديات.

## معايير القبول المرتبطة

| المعيار                     | كيف تحققه هذه الوثيقة                                          |
| --------------------------- | -------------------------------------------------------------- |
| AC-04 — اعتماد Git Workflow | الاستراتيجية + جدول الفروع + معيار الالتزامات + السياسات السبع |

## المراجع

1. وثيقة خطة MVB-PH10.1 (القسم 6).
2. [../../decisions/ADR-0001-monorepo-strategy.md](../../decisions/ADR-0001-monorepo-strategy.md).
3. [../../decisions/adr-0010-git-github.md](../../decisions/adr-0010-git-github.md) — سجل التنفيذ (محدّث).
