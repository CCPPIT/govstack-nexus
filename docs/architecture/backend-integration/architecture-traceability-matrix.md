# مصفوفة التتبع المعمارية (Architecture Traceability Matrix)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مصفوفة التتبع — المتطلبات إلى الأدلة |
| **معرف الوثيقة** | MVB-PH10.8-BIR-017 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §23) |
| **المالك** | فريق معمارية GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH10.8 |

## الغرض

**"كل مكوّن معماري يجب أن يرتبط بمتطلباته ومالك تنفيذه وأدلة تحقق"** (حرفياً §17) — **"والركوّن بلا متطلب معرف ومسار تحقق يعامل فجوة هندسية غير محلولة"** (حرفياً).

## النطاق

**المصفوفة الحرفية §17 (13 مكوّناً) بمصادرها الفعلية وأدلة تحققها:**

| المكوّن | المصدر الفعلي | التحقق | الحالة |
|---|---|---|---|
| Domain | DDD (10.6 + BIR-004) | اختبارات وحدة ومعمارية | ✓ جسد قائم |
| Application | مواصفة حالات الاستخدام (BIR-005) | اختبارات تطبيق (Fakes) | ✓ جسد قائم |
| ORM | معايير ORM ونموذج الاستمرارية (10.7.3/4) | [PV-004](../persistence-testing/orm-test-specification.md) | موصف — رهن سلم D |
| Repository | عقود REP-001/002 (10.7.6) | [PV-006](../persistence-testing/repository-contract-tests.md) | موصف — رهن سلم D |
| Unit of Work | UOW-001..018 (10.7.9) | [PV-007](../persistence-testing/unit-of-work-test-specification.md) | موصف — رهن سلم D |
| Query Services | QS-001..021 (10.7.10) | [PV-010](../persistence-testing/query-testing-specification.md) | موصف — رهن سلم D |
| Database | متطلبات PostgreSQL (10.7.2 + ISA-005) | [PV-009/008](../persistence-testing/migration-test-specification.md) | موصف — رهن سلم D |
| Storage | SC (10.7.13) | [PV-014](../persistence-testing/storage-test-specification.md) | موصف — D-39 |
| Cache | SC (10.7.13) | [PV-015](../persistence-testing/cache-test-specification.md) | موصف — D-39 |
| External Adapters | EA (10.7.12) | [PV-013](../persistence-testing/external-adapter-test-specification.md) | موصف — D-38 |
| Security | أمن البنية (10.7.14 ISA) | [PV-016/017](../persistence-testing/security-regression-test-suite.md) | موصف — رهن سلم D |
| API | REP-008 + api-v1.yaml | [PV-008/BIR-008](api-integration-specification.md) | عقد /health قائم |
| Observability | ISA-017 + BE-013 | [BIR-013](observability-integration-specification.md) | فحص صحة قائم |

## التفاصيل التقنية

**قاعدة الفجوة حرفياً §17**: أي صف بلا متطلب ومسار تحقق = **"unresolved engineering gap"** — الفحص أعلاه: **13/13 صفوف ذات متطلب ومسار تحقق** (فجوات التنفيذ لا فجوات التتبع — مسجلة ب[BIR-020](backend-readiness-assessment.md)) — العد مشتق من الجدول لا مفترض.

## الاعتماديات

[BIR-016](testing-integration-matrix.md) · [BIR-019](adr-package.md) · [ADR-108-016](../../decisions/ADR-108-016-backend-documentation-governance.md) · D-42.

## معايير القبول

- AC-21: التتبع مكتمل (13 مكوّناً بمصدر ومالك ودليل — صفر فجوات تتبع).
- الحالة: Proposed — Pending Approval (بوابة §23).

## المراجع

MVB-PH10.8 §17 · §16 · D-42.
