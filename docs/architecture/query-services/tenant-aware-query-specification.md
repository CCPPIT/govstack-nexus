# مواصفة استعلامات المستأجر والتخويل (Tenant-Aware Query Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة استعلامات المستأجر والتخويل |
| **معرف الوثيقة** | MVB-PH10.7.10-QS-013 |
| **الإصدار / الحالة** | v1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق الهندسة — GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH10.7.10 |

## الغرض

ضمان توافق معمارية خدمات الاستعلام مع **العزل الآمن للمستأجرين والتخويل** — رغم أن التعددية لم تعتمد بعد كاستراتيجية قاعدة بيانات (§12).

## النطاق

متطلبات تصميم العزل فقط — **لا تغيير معمارية المستأجر** (§25 حرفياً) — جاهزية D-27 (النشر الابتدائي مستأجر واحد — ADR-1072-012).

## التفاصيل التقنية

### 1) المتطلبات الستة (§12 حرفياً)

1. **قيود المستأجر مطبقة على حد الوصول للبيانات** (Data-access boundary) — لا في العرض.
2. **تخويل المستخدم مفروض باستقلال عن التصفية الأمامية** (Authorization independent of frontend filtering).
3. **تمييز البيانات العامة عن بيانات المؤسسات الخاصة** (Public vs private organizational data).
4. **مرشحات الاستعلام لا تسمح بتجاوز حدود المستأجر** (Query filters must not allow override of tenant boundaries).
5. **الوصول العابر للمستأجرين يتطلب حالة استخدام مصرحاً بها صراحة** (Cross-tenant access requires explicitly authorized use case).
6. **المعلومات الحساسة لا تظهر في إسقاطات غير مرخصة** (Sensitive information must not appear in unauthorized projections).

### 2) المبدأ الأمني الحاكم (§12 حرفياً)

> **الاستعلام لا يعتمد إطلاقاً على الواجهة الأمامية لتقييد الوصول إلى السجلات السرية — الباك إند يفرض التخويل قبل إرجاع البيانات.**

### 3) الاتساق

- جاهزية المستأجر: صفر tenant في كود الوحدات (فحص آلي مستمر) — التفعيل بمسار D-27/ADR-1072-012.
- الحقول الحساسة مستثناة افتراضياً من الإسقاطات (§6.3 — QS-004) والكاش بمفاتيح مُسندة للمستأجر (§14 — QS-015).
- حدود السياقات (C-17/REP-012): الوصول العابر بعقود معتمدة — لا joins ORM عابرة للملكية (anti-pattern §20).

## الاعتماديات

- [../repository/security-standards.md](../repository/security-standards.md) — معايير الأمن.
- [../repository-implementation/repository-security-requirements.md](../repository-implementation/repository-security-requirements.md) — REP-011.
- [QS-004](read-model-specification.md) · [QS-015](caching-assessment.md) · [QS-019](query-testing-strategy.md).
- [ADR-10710-013](../../decisions/ADR-10710-013-tenant-aware-query-strategy.md).

## معايير القبول

- AC-14: أمن الاستعلامات المدركة-للمستأجر معالج (المتطلبات الستة + المبدأ الحاكم).
- اختبارات الأمن (§19.4) تتحقق من العزل عند التفعيل — لا قبل اعتماد النموذج.

## المراجع

1. مواصفة المرحلة 10.7.10 (§12).
2. [repository-decisions.md](../repository/repository-decisions.md) — D-27.
3. [ADR-1072-012](../../decisions/ADR-1072-012-multi-tenancy-strategy.md).
