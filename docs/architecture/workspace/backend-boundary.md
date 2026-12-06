# مواصفة حدود Backend Workspace (Backend Workspace Boundary)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة حدود الـ Backend داخل الـ Workspace — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.3-DOC-07 |
| **الخرج المرتبط** | WS-007 — Backend Workspace Boundary |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.3 — هندسة الـ Workspace |

## الغرض

توثيق أن الـ Backend يعيش داخل المستودع نفسه لكنه **خارج pnpm Workspace ومنظومة JS/TS إطلاقاً**، مع قواعد الفصل وقناة الاتصال الوحيدة بين Frontend وBackend.

## النطاق

- **يشمل:** apps/backend (بنية ومسؤوليات وقواعد الاستقلالية).
- **لا يشمل:** وحدات الأعمال التفصيلية (توثيق DDD قائم).

## التفاصيل التقنية

### 1) بنية الـ Backend وموضعه الفيزيائي

```
apps/backend/               # [حد منطقي backend/ وفق تسوية C-01 — انظر مواصفة 10.1]
├── config/                 # الإعدادات والـ urls وasgi/wsgi وcelery
├── modules/                # وحدات مجال الأعمال (Bounded Contexts — DDD)
├── shared/                 # النواة المشتركة (أساسات DDD + استثناءات + API)
├── workers/                # مهام Celery والجدولة والمراقبة
├── tests/                  # وحدة / تكامل / عقود / وظيفية
├── manage.py               # نقطة الدخول الإدارية
└── pyproject.toml          # الاعتماديات والإعدادات (Python حصراً)
```

### 2) قواعد الحدود الست الإلزامية (§9)

1. اعتماديات Python تُدار بصورة مستقلة (pyproject.toml + pip/uv المؤجل D-05) — **لا pnpm ولا Turborepo** لاعتماديات أو مهام Python (قاعدة REP-005 الرابعة والسادسة).
2. Django Modular Monolith بحدود Bounded Contexts صارمة.
3. Domain-Driven Design بأربع طبقات، وطبقة Domain نقية بلا Django.
4. Clean Architecture: المنطق منفصل عن تفاصيل التقنية (عقود المستودعات تنفذها البنية التحتية).
5. الـ API ملتزم بعقود OpenAPI (packages/api-contracts — المصدر المرجعي).
6. **عدم ربط Backend مباشرة بحزم Frontend الداخلية** — ولا استيراد كود Backend داخل Next.js.

### 3) قناة الاتصال الوحيدة (إلزامية)

```
Frontend ──HTTP──► Backend REST API (v1) — وفق packages/api-contracts + المغلف القياسي
```
التواصل بين Frontend وBackend يتم عبر **API Contracts وHTTP APIs حصراً** — لا مشاركة كود، ولا استيراد عابر للحدود، ولا توليد أنواع من Python مباشرة (التوليد من عقد OpenAPI في المستقبل).

### 4) منع التسرب (فحص آلي)

سكربت `validate-workspace-boundaries.py` يمنع: استيراد أي شيء من `@nexus/*` في ملفات Python (لا معنى له أصلاً)، واستيراد أي شيء خارج `@nexus/*` عبر الـ Public API في مصادر الحزم — والحدود هنا توثيقية لأن اللغات منفصلة (فحص الاستيراد العميق يشمل الطرفين المتاحين).

## الاعتماديات

- [dependency-boundaries.md](dependency-boundaries.md) · [../repository/repository-architecture.md](../repository/repository-architecture.md) (تسوية C-01/C-05).
- [../domain-driven-design/module-template.md](../domain-driven-design/module-template.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| AC-07 | الاستقلالية الكاملة عن pnpm + قناة الاتصال بالعقود حصراً + القواعد الست |

## المراجع

1. خطة MVB-PH10.3 (§9).
2. [../../api/api-standards.md](../../api/api-standards.md) — المغلف القياسي.
