# مواصفة بيئة الواجهة الأمامية (Frontend Environment Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة بيئة الواجهة الأمامية |
| **معرف الوثيقة** | MVB-PH11.1-DEA-003 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 (الأب معتمد ببوابة §26) |

## الغرض

توثيق معمارية بيئة تطوير الواجهة الأمامية (§6) بمعزوليتها الست — والمرحلة تحدد المعمارية ولا تنفذ ميزات.

## النطاق

مساكن الواجهة (apps/web + حزم المشتركة) ومسؤولياتها العشر وقواعد العزل الست — بلا State Management جديدة ولا اعتماديات إضافية (§21).

## التفاصيل التقنية

### شجرة البيئة (§6.1 حرفياً)

```text
Frontend Development Environment
+-- Node.js Runtime → pnpm → Turborepo
+-- Next.js + React + TypeScript
+-- Tailwind CSS
+-- Design System
+-- API Client
+-- Frontend Testing
```

### الأدلة الفعلية (Repository Inspection)

apps/web بـNext.js ^15.1 / React ^19 / TypeScript ^5.7 / **Tailwind مثبت فعلاً (package.json)** · حزم المشتركة: [packages/design-system](../../../packages/design-system/) (بنظام اختبار vitest — 7 اختبارات) · **packages/i18n (منصات locales — Arabic RTL Support وEnglish LTR Support)** (9 اختبارات) · packages/utilities (6 اختبارات) · packages/api-client · **packages/api-contracts/openapi/api-v1.yaml (عقد OpenAPI النصي القائم)** · packages/shared-types · packages/typescript-config · packages/eslint-config · packages/ui — تسع حزم فعلاً (pnpm-workspace.yaml).

### المسؤوليات (§6.2 حرفياً — عشر)

User Interface Development · Public Portal · **Government Portal** · **Provider Portal** · **Architect Workspace** · Administration Interfaces · **Arabic RTL Support** · **English LTR Support** · API Consumption · Frontend Testing — والبوابات الخمس ميزات مستقبلية بلا تنفيذ (§21: ميزات مجالات الأعمال محظورة).

### قواعد العزل الست (§6.3 حرفياً)

1. **Frontend dependencies تُدار من خلال pnpm** (pnpm-lock.yaml — frozen-lockfile بCI).
2. **لا يتم استيراد Django Modules مباشرة داخل Frontend.**
3. **التواصل مع Backend يتم من خلال APIs.**
4. **API Contracts هي المرجع المشترك للاتفاقيات** (packages/api-contracts/openapi/api-v1.yaml).
5. **يجب تجنب مشاركة أسرار Backend مع المتصفح** (NEXT_PUBLIC_* فقط — صفر أسرار فعلياً).
6. **لا يتم إضافة State Management Library دون حاجة فعلية.**

## الاعتماديات

[DEV-DEL-007 سير العمل المحلي](../devops/local-development-workflow.md) · ADR-11104 (استراتيجية بيئة الواجهة) · BIR-001..020 (docs/architecture/backend-integration/) — عقد التكامل.

## معايير القبول

- **AC-03**: تحديد Frontend Environment — الشجرة والمسؤوليات وقواعد العزل الست أعلاه.
- الحزم التسع كما هي — صفر اعتمادية جديدة (§21 حرفياً).

## المراجع

1. [معمارية بيئة التطوير](development-environment-architecture.md) — DEA-001.
2. [ADR-11104 Frontend Runtime Strategy](../../decisions/ADR-11104-frontend-runtime-strategy.md).
