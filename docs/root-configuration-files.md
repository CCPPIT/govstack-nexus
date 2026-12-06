# شرح ملفات الإعداد الجذرية سطراً بسطر

> ملفات JSON لا تدعم التعليقات تقنياً؛ هذا المستند هو المرجع السطري الرسمي لها (وفق متطلب التوثيق العربي الشامل). الملفات النصية/YAML/TOML تحمل تعليقاتها داخلها مباشرة.

## package.json (الجذر)

| السطر                      | القيمة                | الشرح                                                 |
| -------------------------- | --------------------- | ----------------------------------------------------- |
| name                       | `govstack-nexus`      | اسم المستودع البرمجي الرسمي                           |
| version                    | `0.1.0`               | إصدار المرحلة 10 الأولي                               |
| private                    | `true`                | منع النشر العرضي إلى npmRegistry                      |
| description                | Monorepo foundation   | وصف المشروع                                           |
| packageManager             | `pnpm@9.15.9`         | تثبيت إصدار pnpm حصراً عبر corepack (REP-005)          |
| engines.node               | `>=20.11.0`           | الحد الأدنى لإصدار Node المدعوم                       |
| scripts.dev                | `turbo run dev`       | تشغيل تطوير كل الحزم بالتوازي عبر Turborepo (REP-006) |
| scripts.build              | `turbo run build`     | بناء إنتاجي منسق مع كاش                               |
| scripts.typecheck          | `turbo run typecheck` | فحص أنواع TypeScript في كل الحزم                      |
| scripts.test               | `turbo run test`      | تشغيل الاختبارات المنسقة                              |
| scripts.validate:structure | python script         | التحقق من هيكل المستودع (بوابة 10.8)                  |
| scripts.backend:dev        | cd + runserver        | تشغيل Backend محلياً                                   |
| scripts.backend:test       | cd + pytest           | اختبارات الوحدة للـ Backend                           |
| scripts.docker:up/down     | compose up/down       | تشغيل/إيقاف بنية التطوير (REP-009)                    |
| devDependencies.turbo      | ^2.3.3                | أداة تنسيق البناء وحيدة في الجذر                      |

## turbo.json (Turborepo v2)

| المفتاح             | القيمة                  | الشرح                                     |
| ------------------- | ----------------------- | ----------------------------------------- |
| $schema             | schema.json             | تلميح الإكمال للمحرر                      |
| ui                  | `stream`                | عرض سجلات المهام الحية                    |
| globalEnv           | NODE_ENV                | متغيرات البيئة التي تلغي الكاش عند تغيرها |
| tasks.build         | dependsOn `^build`      | يبني الاعتماديات (الحزم المحلية) أولاً     |
| tasks.build.outputs | .next/**, dist/**       | مجلدات الكاش المجمعة                      |
| tasks.dev           | cache:false, persistent | وضع التطوير: بلا كاش ولا إنهاء            |
| tasks.typecheck     | dependsOn `^build`      | الفحص بعد بناء الاعتماديات                |
| tasks.test          | dependsOn `^build`      | الاختبار بعد البناء                       |

## apps/web/tsconfig.json

| المفتاح      | الشرح                                                        |
| ------------ | ------------------------------------------------------------ |
| extends      | وراثة إعدادات `@nexus/typescript-config/nextjs.json` الموحدة |
| paths."@/*"  | الاسم المستعار لطبقات FSD (imports مثل `@/widgets/...`)      |
| plugins.next | دعم إضافات Next في المحرر                                    |
| include      | next-env.d.ts + المصادر + أنواع .next المولدة                |
| exclude      | استبعاد node_modules ومجلد الاختبارات                        |


## الملفات الجديدة في المرحلة 10.2 (ROOT-009 / ROOT-010)

### .prettierrc.json

| المفتاح | القيمة | الشرح |
|---|---|---|
| $schema | schemastore/prettierrc | إكمال تلقائي في المحرر |
| printWidth | `120` | عرض السطر الموحد (يتسع للتعليقات العربية) |
| tabWidth / useTabs | `2` / `false` | مسافتان بادئة لا Tab |
| semi / singleQuote | `true` / `false` | فاصلة منقوطة + اقتباس مزدوج (توافق أسلوب الكود القائم) |
| trailingComma | `"all"` | فواصل تذييل موحدة (أسلوب ES الحديث) |
| endOfLine | `"lf"` | نهايات سطر Unix متوافقة مع .editorconfig |
| proseWrap | `"preserve"` | عدم لف النصوص — حماية المحتوى العربي |

**نطاق التنفيذ (قرار موثق):** `format`/`format:check` محصورة بامتدادات `ts/tsx/js/mjs/cjs/json/yml/yaml/css` مع أنماط نيف صريحة للمولّد آلياً (.next · pnpm-lock.yaml · staticfiles...) — وملفات **Markdown العربية مستثناة بالكامل (قرار D-09)**. تنسيق Python يُدار عبر `ruff format` في pyproject.toml (لا دخول لـ Prettier).

### .npmrc

| الإعداد | الشرح |
|---|---|
| `engine-strict=true` | فرض engines.node الصارم (قابلية تكرار التثبيت) |
| `auto-install-peers=true` | تثبيت الوسيطة تلقائياً (الافتراضي من pnpm v8 — موثق صراحة) |
| `prefer-frozen-lockfile=true` | الالتزام بالقفل عند التوفر (REP-006 قاعدة القفل 6) |

ملاحظة §12: لا إعدادات مفهومة جزئياً ولا تعطيل لأي فحص أمان — السجل يبقى الافتراضي الرسمي (npmjs).

### سكربتات الجذر الجديدة في package.json / turbo.json

| السكربت/المهمة | الأمر | الغرض |
|---|---|---|
| `pnpm lint` | `turbo run lint` | ESLint عبر الحزم التي تعرف المهمة (§6: لا افتراض توفرها في كل حزمة) |
| `pnpm format` / `format:check` | `prettier --write/--check` | التنسيق الموحد على مستوى الجذر (ليس مهمة رسم بياني — قرار موثق) |
| turbo `format:check` | `outputs: []` | بلا كاش مخرجات — فحص وليس بناء (قاعدة §6) |

### تسوية C-05 — موضع pyproject.toml

خطة 10.2 (§3) تعرض `pyproject.toml` في الجذر؛ الموضع الفيزيائي المعتمد `apps/backend/pyproject.toml` (اتساقاً مع C-01 وقرار Monorepo). أي نقل مستقبلي يتطلب ADR.
