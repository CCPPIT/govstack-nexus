# مواصفة معمارية الحزم المشتركة (Shared Packages Architecture)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة معمارية الحزم المشتركة — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.3-DOC-03 |
| **الخرج المرتبط** | WS-003 — Shared Packages Architecture |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.3 — هندسة الـ Workspace |

## الغرض

تحديد الحزم المشتركة التسع ومسؤوليات كل منها وحدود ما **يجب ألا** تحتويه، مع حالة التنفيذ الفعلية لكل حزمة — بوصفها وظائف قابلة لإعادة الاستخدام بين التطبيقات لا مجرد مجلدات.

## النطاق

- **يشمل:** الحزم السبع الوظيفية + حزم الإعدادات الثنائية، وقواعد المحتوى المحظور.
- **لا يشمل:** معايير التصميم الداخلي للحزمة (WS-004) وحدود الاعتماد (WS-005).

## التفاصيل التقنية

### 1) الحزم الوظيفية السبع — المسؤوليات والممنوعات وحالة التنفيذ

| الحزمة | المسؤوليات (§5) | يجب ألا تحتوي | حالة التنفيذ |
|---|---|---|---|
| `@nexus/ui` | Buttons · Inputs · Dialogs · Dropdowns · Tables · Navigation · عناصر واجهة قابلة لإعادة الاستخدام | أي Business Logic خاص بالمنصة | ✅ Button · Card · Badge (تتوسع في 10.4) |
| `@nexus/design-system` | Design Tokens · Color System · Typography · Spacing · Radii · Shadows · إرشادات المكونات · معايير الوصول | مكونات React أو منطق — رموز فقط | ✅ colors · spacing · radii · fontStack |
| `@nexus/api-client` | HTTP Client · Request Config · Response Handling · Error Normalization · Token Integration | أي Backend Business Logic | ✅ ApiClient + ApiClientError + get/post |
| `@nexus/api-contracts` | API Schemas · Request/Response Contracts · Validation Schemas · API Versions | أي كود تنفيذي — عقود فقط | ✅ OpenAPI 3.1 (/health) |
| `@nexus/shared-types` | Generic Shared Types · Common Interfaces · Type Definitions | مستودع عشوائي لكل أنواع النظام — أنواع Domain تبقى في نطاقها | ✅ PortalId · Locale · ApiResponse · Paginated · HealthStatus |
| `@nexus/i18n` | Language Config · Locale Utilities · Translation Helpers · Language Detection · ar/en · RTL/LTR Utilities | نصوص خاصة بميزة واحدة (تبقى في ميزتها) | ✅ قواميس ar/en + getDictionary + getLocaleDirection |
| `@nexus/utilities` | Generic Formatting · Common Helpers · Utility Functions | وظائف خاصة بالمجالات التجارية (§5.7 ممنوع صراحة) | ✅ cn · isRtlLocale · formatDate · slugify (+ اختبارات vitest) |

### 2) حزم الإعدادات الثنائية

| الحزمة | المسؤولية | طبيعة الاستهلاك |
|---|---|---|
| `@nexus/eslint-config` | إعدادات ESLint الموحدة (Flat Config) | استيراد في eslint.config.mjs لكل تطبيق/حزمة |
| `@nexus/typescript-config` | إعدادات TS الموحدة (base / react-library / nextjs) | extends في tsconfig.json لكل عضو |

### 3) قاعدة المحتوى المشترك (إلزامية)

الوظيفة المشتركة تنتقل إلى حزمة **فقط** بعد: (1) احتياج فعلي من عضوين فأكثر، (2) مراجعة معمارية موثقة، (3) تحديد الحزمة الصحيحة وفق جدول المسؤوليات أعلاه — وتُرفض أي وظيفة مجال تجاري (تنتمي لوحدة الـ Backend أو ميزة الـ FSD).

## الاعتماديات

- [package-design-standards.md](package-design-standards.md) (WS-004) · [dependency-boundaries.md](dependency-boundaries.md) (WS-005).
- README كل حزمة (التوثيق المعماري المعماري لكل عضو).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| AC-02 + AC-03 | تحديد الحزم التسع + جدول مسؤولية/ممنوعات/حالة لكل حزمة |

## المراجع

1. خطة MVB-PH10.3 (§5).
2. [../repository/repository-architecture.md](../repository/repository-architecture.md).
