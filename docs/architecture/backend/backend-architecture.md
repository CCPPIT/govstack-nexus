# مواصفة معمارية Backend (Backend Architecture Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة معمارية Backend — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.5-DOC-01 |
| **الخرج المرتبط** | BE-001 — Backend Architecture Specification |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.5 — هندسة أساس الـ Backend |

## الغرض

تأسيس بنية Backend موثوقة قابلة للتوسع والصيانة والاختبار — Modular Monolith + DDD + Clean Architecture + API-First — دعماً لمنصة حكومية عالمية، دون بناء Marketplace أو ميزات أعمال (نطاق §18 محترم حرفياً).

## النطاق

- **يشمل:** الأسلوب المعماري، التدفق الرفيع المستوى، قواعد الاعتماد بين الطبقات، مسؤوليات كل طبقة.
- **لا يشمل:** تفاصيل الوحدات (DOC-04) والإعدادات (DOC-05) وكل معيار منفصل.

## التفاصيل التقنية

### 1) الأسلوب المعماري المعتمد

النظام **تطبيق Backend واحد مقسوم داخلياً لوحدات مستقلة منطقياً** — Modular Monolith لا يعني مجلداً واحداً لكل الوظائف، وDDD لا يعني مجلدات كثيرة بلا حدود نطاقية حقيقية (§4.1 حرفياً). **الدليل المرجعي المنفذ**: وحدة `identity_access` بأربع طبقات كاملة كقالب DDD رسمي.

### 2) التدفق الرفيع المستوى (§4.2 — كما هو منفذ)

```
WEB (apps/web) ──HTTPS/API──► Django REST Framework
  → Presentation (views/serializers/permissions — رقيقة)
  → Application (commands/queries/handlers)
  → Domain (entities/value_objects/services/events — نقي بلا Django)
  → Infrastructure (ORM/repos/migrations) → PostgreSQL
  → GovStack Integrations (عبر واجهات المبادلات — هيكل فقط)
```

### 3) قواعد الاعتماد الست (§4.3) وحالتها

| القاعدة | الحالة | الفرض الآلي |
|---|---|---|
| Domain لا يعتمد Django/DRF/PostgreSQL | ✅ منفذة | validate-backend-layers.py + اختبارات معمارية pytest |
| Application تعتمد عقود Domain | ✅ | نفس الفحص (قاعدة 2) |
| Infrastructure تنفذ Interfaces | ✅ (django_user_repository ينفذ عقد المستودع) | مراجعة |
| Presentation رقيقة تحوّل لـ Commands/Queries | ✅ (views تفوض) | مراجعة |
| لا Business Logic في Views/Serializers | ✅ | مراجعة |
| الاعتماديات نحو الداخل لا العكس | ✅ | الفاحص الآلي |

### 4) علاقة Django Apps بالوحدات (قرار §8 الموثق)

كل Bounded Context يُنشأ **Django App واحداً** يحيط بالطبقات الأربع (`apps.py` + `MIGRATION_MODULES` يعيد توجيه الترحيلات إلى `infrastructure/persistence/migrations`) — الربط الموثق: App = حاوية تقنية للوحدة، وليس الوحدة نفسها.

## الاعتماديات

- [clean-architecture-rules.md](clean-architecture-rules.md) · [ddd-module-standards.md](ddd-module-standards.md).
- [../workspace/backend-boundary.md](../workspace/backend-boundary.md) (WS-007 — حد pnpm) · [../../decisions/ADR-0001-monorepo-strategy.md](../../decisions/ADR-0001-monorepo-strategy.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| اعتماد Backend Architecture | الأسلوب + التدفق + القواعد الست بحالتها المنفذة |

## المراجع

1. خطة MVB-PH10.5 (§1، §2، §4).
2. [../../validation/phase-10.5-validation-report.md](../../validation/phase-10.5-validation-report.md).
