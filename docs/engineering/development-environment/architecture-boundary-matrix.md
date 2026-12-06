# مصفوفة الحدود المعمارية (Architecture Boundary Matrix)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مصفوفة الحدود المعمارية |
| **معرف الوثيقة** | MVB-PH11.1-DEA-012 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 (الأب معتمد ببوابة §26) |

## الغرض

الالتزام بالحدود السبع (§15) بحرفيتها: لكل مكوّن مسؤولية مسموحة ومسؤولية محظورة — Separation of Concerns (§2) — والتحقق الحي بالاختبارات المعمارية والمحققين.

## النطاق

المصفوفة السبعية + آليات الإنفاذ الفعلية — بلا تعديل كود (§21).

## التفاصيل التقنية

### المصفوفة الحرفية (§15)

| المكوّن | المسؤولية المسموحة | المسؤولية المحظورة |
|---|---|---|
| Frontend | UI and API Consumption | **Direct Database Access** |
| Backend | Business and Application Logic | **Frontend Rendering Responsibilities** |
| Domain | Business Rules | **Django / HTTP Dependencies** |
| Infrastructure | Database and External Adapters | **Business Policy Ownership** |
| Database | Persistent Data | **Direct Frontend Access** |
| CI | Validation and Build | **Unapproved Production Changes** |
| Docker | Environment Packaging | **Replacing Architecture Governance** |

### آليات الإنفاذ الفعلية (Repository Inspection)

1. **اختباران معماريان حيان**: tests/architecture/test_layer_boundaries.py + test_module_graph.py (من 22 الاختبار الحي).
2. **فاحص الطبقات**: scripts/validation/validate-backend-layers.py — صفر مخالفات (تشغيل فعلي بالمحقق).
3. **ISA-005**: معلمية ORM حصراً — صفر raw SQL بالوحدات (مدقق آلي).
4. **نقاء المجال**: صفر django/Mapper/Transaction/QuerySet بمجلد domain (مدقق آلي) — الحد الثالث محقق.
5. **لا وصول مباشر للقاعدة من الواجهة**: packages/api-client عبر /api/v1/ حصراً — الحد الأول والخامس.
6. **CI كحارس**: صفر تغييرات إنتاجية غير معتمدة — البنية المجمدة بمحقق المرحلة — الحد السابع.
7. **Docker تغليف حصراً**: governance/architecture يحكم المعمارية — الحد الثامن؟ لا — الحد الأخير (استبدال الحوكمة محظور).

### قاعدة التوسعة

أي مكوّن جديد يدخل المصفوفة بقرار ADR معتمد يحدد مسؤوليتين (مسموحة/محظورة) قبل التنفيذ — لا مكوّن بلا حد.

## الاعتماديات

[DEV-DEL-010 خطة الجودة](../devops/code-quality-automation-plan.md) · [مواصفة بيئة الواجهة](frontend-environment-specification.md) (عزل Frontend) · [مواصفة بيئة الخلفية](backend-environment-specification.md) (عزل الطبقات) · ADR-11101 (المعمارية الحاكمة).

## معايير القبول

- **AC-12**: تحديد Architectural Boundaries — المصفوفة السبعية أعلاه حرفياً.
- **AC-15**: مراجعة التكامل مع Phase 10.8 — آليات الإنفاذ هي نفسها سجلات 10.8 (ISA-005 · اختبارات المعمارية · فاحص الطبقات) مستمرة.

## المراجع

1. [خط الأساس الأمني](development-security-baseline.md) — DEA-011.
2. سجلات BIR-001..020 (docs/architecture/backend-integration/) — الأساس المتكامل.
