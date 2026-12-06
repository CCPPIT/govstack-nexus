# مواصفة معمارية Monorepo Workspace (Workspace Architecture)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة معمارية Monorepo Workspace — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.3-DOC-01 |
| **الخرج المرتبط** | WS-001 — Monorepo Workspace Architecture |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.3 — هندسة الـ Workspace |

## الغرض

تصميم بنية Workspace تفصل التطبيقات عن المكتبات المشتركة داخل مستودع واحد، بحيث يمتلك كل عضو **مسؤولية واضحة، وحدوداً معمارية محددة، واعتماديات موثقة** — تأسيساً لنظام يضمن: عزل الـ Workspace، إدارة الاعتماديات، إعادة استخدام الحزم، تنسيق البناء، اتساق التطوير، حدود المعمارية، الاختبار المستقل، التطوير القابل للتوسع، وقاعدة كود قابلة للصيانة.

## النطاق

- **يشمل:** أعضاء الـ Workspace وأدوارهم وقواعد الإنشاء عند الحاجة ومواءمة الوثيقة مع الواقع الفيزيائي.
- **لا يشمل:** تفاصيل كل حزمة (WS-003) وحدود الاعتماد (WS-005) وسير البناء (WS-008).

## التفاصيل التقنية

### 1) بنية الـ Workspace وأدوار الأعضاء

```
govstack-nexus/
├── apps/                      # التطبيقات القابلة للنشر (JS/TS Workspace)
│   ├── web/                   # التطبيق الرئيسي متعدد البوابات
│   └── docs-site/             # موقع التوثيق التقني (محجوز — يُنفذ عند الحاجة)
├── packages/                  # الحزم المشتركة (JS/TS Workspace)
│   ├── ui/ · design-system/ · api-client/ · api-contracts/
│   ├── shared-types/ · i18n/ · utilities/
│   └── eslint-config/ · typescript-config/   # حزم إعدادات
└── apps/backend/              # [حد backend/ وفق C-01] — Python مستقل عن pnpm حصراً
```

| الـ Workspace | المسؤولية |
|---|---|
| apps/web | تطبيق Next.js الرئيسي للمستخدمين |
| apps/docs-site | موقع التوثيق التقني (معرف — تنفيذ مؤجل) |
| packages/ui | مكونات واجهة قابلة لإعادة الاستخدام |
| packages/design-system | رموز التصميم والمعايير البصرية |
| packages/api-client | اتصال API موثق بالأنواع |
| packages/api-contracts | تعريفات عقود الـ API |
| packages/shared-types | أنواع TypeScript المشتركة |
| packages/i18n | أدوات التعريب والتوطين |
| packages/utilities | أدوات مساعدة عامة قابلة لإعادة الاستخدام |
| packages/eslint-config | إعدادات ESLint المشتركة |
| packages/typescript-config | إعدادات TypeScript المشتركة |
| apps/backend | Backend بـ Python/Django — يُدار بصورة مستقلة تماماً |

### 2) مبدأ الإنشاء عند الحاجة (إلزامي — §16)

لا يُنشأ Workspace/Package لمجرد استكمال شجرة المجلدات؛ كل عضو يجب أن يكون له **مبرر وظيفي وحدود ومسؤولية موثقة**. الحالة الفعلية الموائمة: 9 حزم packages + تطبيق web **منفذة بمحتوى حقيقي**، وdocs-site معرف ومؤجل تنفيذه (يُنشأ عند بدء مرحلة التوثيق التفاعلي).

### 3) الحكم على العضوية

عضو الـ Workspace هو أي مجلد يطابق أنماط `pnpm-workspace.yaml` (`apps/*` و`packages/*`) **ويحوي package.json صالحاً**. أي مجلد بلا package.json ليس عضواً (لا يُبنى ولا يُنشر ولا تدخل فيه أدوات الـ Workspace).

## الاعتماديات

- [../repository/workspace-strategy.md](../repository/workspace-strategy.md) (REP-005 — الأدوات والقواعد السبع).
- [dependency-boundaries.md](dependency-boundaries.md) — حدود الاتجاه والمنع الدائري.
- [../../decisions/ADR-0001-monorepo-strategy.md](../../decisions/ADR-0001-monorepo-strategy.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| AC-01 + AC-02 | جدول الأعضاء الاثني عشر بأدوارهم + قواعد العضوية والإنشاء عند الحاجة |

## المراجع

1. خطة MVB-PH10.3 (§3، §16).
2. [../../validation/phase-10.3-validation-report.md](../../validation/phase-10.3-validation-report.md).
