# بنية المستودع الرسمية — GOVSTACK NEXUS

> هذه البنية هي **البنية المستهدفة** المعتمدة في المرحلة 10، وتُنفَّذ تدريجياً حسب احتياج كل مرحلة — وفق ملاحظة الخطة الأصلية: "لن تُنشأ جميع المكونات الفارغة دفعة واحدة".

## الشجرة الرسمية

```
govstack-nexus/
├── apps/                          # التطبيقات القابلة للنشر
│   ├── web/                       # تطبيق الويب الموحد متعدد البوابات (Next.js + FSD)
│   └── docs-site/                 # موقع التوثيق (محجوز — مرحلة لاحقة)
├── backend/                       # [apps/backend] Django Modular Monolith بمعمارية DDD
│   ├── config/                    # الإعدادات: settings ×4 + urls + asgi + wsgi + celery
│   ├── modules/                   # 16 مجال أعمال (Bounded Contexts)
│   ├── shared/                    # النواة المشتركة: أساسات DDD + الاستثناءات + الـ API
│   ├── workers/                   # مهام Celery والجدولة والمراقبة
│   └── tests/                     # وحدة / تكامل / عقود / وظيفية
├── packages/                      # الحزم المشتركة (pnpm workspace)
│   ├── ui/                        # مكونات الواجهة الموحدة
│   ├── design-system/             # رموز التصميم (المصدر الوحيد للحقائق البصرية)
│   ├── api-client/                # عميل HTTP الموحد
│   ├── api-contracts/             # عقود OpenAPI (REP-008)
│   ├── shared-types/              # الأنواع المشتركة
│   ├── i18n/                      # التعريب والتوطين (عربي RTL + إنجليزي)
│   ├── eslint-config/             # قواعد ESLint الموحدة
│   ├── typescript-config/         # إعدادات TypeScript الموحدة
│   └── utilities/                 # الأدوات المساعدة المشتركة
├── integrations/                  # التكاملات الخارجية
│   ├── govstack/                  # مواصفات وبلوكات ومحولات GovStack
│   └── external-providers/        # مزودو خدمات خارجيون آخرون
├── integrations/ai/               # موارد الذكاء الاصطناعي (prompts/knowledge/evaluations)
├── infrastructure/                # البنية التحتية
│   ├── docker/                    # docker-compose + Dockerfiles
│   ├── database/ · cache/ · storage/ · monitoring/ · security/
│   └── environments/              # development / staging / production
├── docs/                          # التوثيق الهندسي والمنتجي (Markdown — REP-011)
│   ├── architecture/ · domain-driven-design/ · database/ · api/
│   ├── security/ · integrations/ · infrastructure/ · testing/
│   ├── product/ · discovery/ · requirements/
│   ├── decisions/                 # قرارات البنية ADR (REP-001..012)
│   └── validation/ · reports/     # تقارير المراحل
├── governance/                    # الحوكمة: سياسات وامتثال وأمان
├── tests/                         # اختبارات المستوى الأعلى: e2e / performance / security
├── scripts/                       # السكربتات: development / database / validation / release
└── .github/                       # workflows + قوالب القضايا وطلبات الدمج
```

## اصطلاحات التسمية الموحدة (Naming Conventions)

| العنصر                          | الاصطلاح             | مثال                                       |
| ------------------------------- | -------------------- | ------------------------------------------ |
| مجلدات وملفات Python            | snake_case           | `identity_access/` · `user_repository.py`  |
| وحدات المجال (Bounded Contexts) | snake_case مفرد/وصفي | `marketplace_catalog` · `audit_governance` |
| ملفات TypeScript/TSX            | kebab-case           | `portal-card.tsx` · `home-page.tsx`        |
| حزم pnpm                        | `@nexus/<kebab>`     | `@nexus/shared-types`                      |
| تطبيقات pnpm                    | `@nexus/<name>`      | `@nexus/web`                               |
| ملفات التوثيق                   | kebab-case           | `system-overview.md`                       |
| قرارات البنية                   | `adr-XXXX-kebab.md`  | `adr-0001-monorepo.md`                     |
| المتغيرات في Python             | snake_case           | `password_hash`                            |
| المتغيرات في TypeScript         | camelCase            | `pageSize`                                 |
| الأسماء في قواميس i18n          | مسارات مسبقة بالقسم  | `portals.government.title`                 |

## ما تم تنفيذه فعلياً في المرحلة 10 وما هو محجوز

| المكوّن                                            | الحالة                                |
| ------------------------------------------------- | ------------------------------------- |
| config + settings ×4 + celery + urls + asgi/wsgi  | ✅ منفذ ومُتحقق منه                    |
| shared (أساسات DDD + استثناءات + API)             | ✅ منفذ ومُتحقق منه                    |
| modules/identity_access (الوحدة المرجعية الكاملة) | ✅ منفذة مع ترحيل واختبارات           |
| باقي 15 وحدة مجال                                 | 📁 README تمهيدي فقط — تُبنى تدريجياً   |
| apps/web (5 بوابات + طبقات FSD)                   | ✅ مبنية ومُتحقق منها                  |
| الحزم التسع packages/*                            | ✅ أساسات حقيقية قابلة للاستهلاك      |
| integrations/govstack + ai                        | 📁 بنية موثقة — تُملأ مع مراحل التكامل |
| infrastructure/docker                             | ✅ compose + Dockerfiles جاهزة        |
