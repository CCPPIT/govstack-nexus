# مواصفة حدود الاعتماد للبنية التحتية (Dependency Boundary Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة حدود اعتماد مكونات البنية التحتية — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.1-DOC-02 |
| **الخرج المرتبط** | ARD-002 — Dependency Boundary Specification |
| **الإصدار / الحالة** | 1.0 — Proposed (مفروض آلياً جزئياً) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.7.1 — مراجعة معمارية البنية التحتية |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

اعتماد جدول §4.2 (مسموح/ممنوع) كامتداد لقواعد الاعتماد المعتمدة في 10.6 DOC-15 — بتحديد ما يخص البنية التحتية تحديداً.

## النطاق

- **يشمل:** المصفوفة الموسعة، آلية الفرض، ما ينفذ اليوم وما يراقب عند النضوج.
- **لا يشمل:** اختبارات Persistence الفعلية (10.7.15).

## التفاصيل التقنية

### 1) مصفوفة الاعتماد المعتمدة (§4.2)

| المكوّن | يعتمد على | ممنوع اعتماده | الفرض |
|---|---|---|---|
| Domain | Python Stdlib + النواة المشتركة | Django ORM · DRF · أي Driver | ✅ آلياً (الفحص المزدوج) |
| Application | عقود Domain | تفاصيل HTTP | ✅ آلياً |
| Infrastructure | عقود Domain/Application | Frontend · منطق أعمال | ✅ الاتجاه النقائي + مراجعة |
| Presentation | واجهات Application | Internal Persistence Models | ✅ منع عبور الوحدات (كلياً) |
| Repository Adapter | Django ORM | Frontend Components | ✅ موقع الطبقة يفرضه |

قاعدة إلزامية عامة: **Dependency Direction نحو الطبقات الداخلية حصراً** — المفروض آلياً منذ 10.5 وتمديدات 10.6 (دوران الوحدات + اتجاه النواة).

### 2) إضافات المراجعة الحالية (تراقب مع أول تنفيذات 10.7.x)

1. Mapper لا يُستورد من Presentation ولا من Application (التحويل حكر Infrastructure).
2. Migrations لا تُستورد من أي طبقة (توليد آلي حصراً — استبعادها أصلاً من ruff).
3. Query Services (مستقبلاً) تلتزم حدود الحد الأول (Persistence) ولا تُستدعى إلا عبر Application.

## الاعتماديات

- [../domain/dependency-rules.md](../domain/dependency-rules.md) · [../backend/clean-architecture-rules.md](../backend/clean-architecture-rules.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| اعتماد Dependency Direction | المصفوفة الخماسية + القاعدة العامة + الفرض القائم |

## المراجع

1. خطة MVB-PH10.7.1 (§4.2).
2. [../../validation/phase-10.7.1-validation-report.md](../../validation/phase-10.7.1-validation-report.md).
