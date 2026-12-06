# مواصفة توافق DDD وClean Architecture — DDD Compatibility Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة توافق DDD وClean Architecture (BE-008 — §10) |
| **معرف الوثيقة** | MVB-PH11.1.4-BE-008 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## الغرض

تقييم توافق Django مع DDD وClean Architecture (§9/§10) — المبدأ الحرفي: **"Django هو Framework، وليس هو Domain Model"** و**"يجب أن يبقى Domain Layer مستقلاً عن Django قدر الإمكان"**.

## النطاق

المبدأ §10.1 + هيكل الوحدة §10.2 + اتجاه الاعتماد وقواعده §10.3 — بجرد فعلي وآلي.

## التفاصيل التقنية

### 1) المبدأ (§10.1) — الدليل الفعلي

identity_access/domain: كيانات وvalue objects وrepositories وservices **بلا أي استيراد Django ORM أو HTTP** — التحقق خارج Django ممكن فعلاً (tests/unit/domain/test_user_entity.py حي دون خادم) — وinfrastructure/external_services/django_password_hasher.py هو المكان الحصري لتفاصيل Django (عكس الاعتماد).

### 2) اتجاه الاعتماد (§10.3) — القواعد الست وحالة كل قاعدة آلياً

| القاعدة | الحالة |
|---|---|
| Domain لا يعتمد على Django ORM | آلية — فاحص طبقات (exit 0) وtests/architecture/test_layer_boundaries.py |
| Domain لا يعتمد على HTTP | آلية — نفس الفاحص |
| Application ينفذ Use Cases | register_user + get_user حياً |
| Infrastructure تنفذ Repository Interfaces | django_user_repository ينفذ user_repository |
| Presentation تتعامل مع HTTP وSerialization | serializers/views بpresentation حصراً |
| **"لا يتم وضع Business Rules داخل Views أو Serializers"** | آلية — Layer Boundaries |

### 3) **"يجب التوازن بين نقاء المعمارية وتعقيد المشروع؛ لا ينبغي إنشاء طبقات شكلية دون قيمة حقيقية"** (§10.3 حرفياً)

التطبيق العملي الموثق: الوحدات الـ15 المعلنة لا تُفرغ لها طبقات شكلية الآن — الطبقات تُنشأ **عند أول كود فعلي لكل وحدة** بقرار — وidentity_access نموذج المرجع — وkernel المشترك (shared/domain/base.py · shared/api) يمنع تكرار البنية بين الوحدات.

### 4) الحدود التسمية الموثقة

application/interfaces موجود بالمسار المكافئ (domain/repositories واجهات) — aggregates فارغة قائمة معلنة — التوحيد التسمي بقرار ADR-1368 (Pending) دون إعادة هيكلة (§25).

## الاعتماديات

[backend-structure-specification.md](backend-structure-specification.md) · scripts/validation/validate-backend-layers.py · ADR-1368 · [../architecture-boundary-matrix.md](../architecture-boundary-matrix.md).

## معايير القبول

AC-09 (توافق DDD مقيَّم) — المبدأ + القواعد الست الآلية + التوازن الحرفي.

## المراجع

- [../backend-environment-specification.md](../backend-environment-specification.md) — الأم · [testing-specification.md](testing-specification.md) — BE-014.
