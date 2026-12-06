# مواصفة معمارية التعريب والتوطين (Internationalization Architecture)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة معمارية التعريب والتوطين — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.4-DOC-08 |
| **الخرج المرتبط** | FE-008 — Internationalization Architecture |
| **الإصدار / الحالة** | 1.0 — Proposed (منفذ) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.4 — هندسة أساس الواجهة الأمامية |

## الغرض

اعتماد بنية ترجمة مصممة من البداية لاستخدام دولي: قواميس مجزأة ببنية الخطة، توجيه لغوي، وتسوية قرار next-intl (C-09/D-15).

## النطاق

- **يشمل:** بنية locales، التوجيه اللغوي، تسطير التنسيقات (تاريخ/رقم/عملة)، رسائل التحقق المعربة.
- **لا يشمل:** إدارة ترجمة متعددة الفرق (منصة إدارة ترجمات — لاحقاً).

## التفاصيل التقنية

### 1) البنية المعتمدة (وفق §10 — منفذة في @nexus/i18n)

```
packages/i18n/
├── locales/
│   ├── ar/ · en/          # لكل لغة: common.json · navigation.json · validation.json
├── src/
│   ├── config/            # DEFAULT_LOCALE · SUPPORTED_LOCALES · isLocale (حراسة)
│   ├── messages/          # getMessages(locale) المُجَزَّأة + getDictionary المُدمَج (توافق قائم)
│   └── utilities/         # getLocaleDirection · localeHref (بناء روابط واعية باللغة)
└── package.json · tests/
```

**مبدأ صارم (§10):** لا نصوص معروضة تحتاج ترجمة داخل المكونات — صفحات البوابات الأربع اعادت هيكلتها: نصوصها من القاموس (كانت معلقة عربياً).

### 2) تسوية C-09 — next-intl مقابل النظام الداخلي

المتطلبات التسعة (Language Switching · Locale-Based Routing · Translation Management · Date/Number/Currency Formatting · RTL/LTR · Localized Validation · Unicode) يستوفيها النظام الداخلي للمؤسسة الحالية (routing `[locale]` + middleware + قواميس JSON + أدوات Intl الأصلية) — **اعتماد next-intl مؤجل (D-15)** عند نمو الاحتياج (ICU، أسماء متعددة، إدارة ترجمة خارجية)، ولن يُعتمد إلا بسجل اعتماد كامل.

### 3) التوجيه والتبديل

Routing: قطعة `[locale]` + Middleware (FE-003) · Switching: روابط تبديل اللغة في الرأس عبر `localeHref()` (حفظ المسار على مستوى الجذر — تبديل عميق كامل عند أول صفحات ديناميكية).

### 4) التنسيقات المحلية

سياسة: استخدام `Intl.DateTimeFormat/NumberFormat` بـ locale ممرر — أدوات التنسيق تعيش في @nexus/utilities وتستقبل اللغة إلزامياً؛ العملة الافتراضية موثقة في الإعدادات (لا افتراض صامت).

## الاعتماديات

- [app-router-architecture.md](app-router-architecture.md) · [rtl-ltr-standards.md](rtl-ltr-standards.md).
- [../repository/repository-decisions.md](../repository/repository-decisions.md) — C-09/D-15.

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| AC-07 | البنية المنفذة + التسوية الموثقة + المتطلبات التسعة |

## المراجع

1. خطة MVB-PH10.4 (§10).
2. [../../validation/phase-10.4-validation-report.md](../../validation/phase-10.4-validation-report.md).
