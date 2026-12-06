# مصفوفة تكامل الاختبار (Testing Integration Matrix)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مصفوفة تكامل الاختبار — تغطية متتبعة |
| **معرف الوثيقة** | MVB-PH10.8-BIR-016 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §23) |
| **المالك** | فريق معمارية GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH10.8 |

## الغرض

خريطة تغطية الاختبار — **"متطلبات الاختبار التسع حرفياً §14.2"** — بمرجع المواصفة والدليل الفعلي والفجوة المسجلة لكل صف.

## النطاق

| متطلب الاختبار | المواصفة المالكة | الدليل الفعلي | الفجوة المسجلة |
|---|---|---|---|
| وحدة مجال | [PV-001/004](../persistence-testing/persistence-testing-strategy.md) | test_user_entity.py | — |
| حالات استخدام التطبيق | PV-001 | test_register_user.py (Fakes) | — |
| تكامل مستودعات | [PV-006](../persistence-testing/repository-contract-tests.md) | موصف (REP-T01..T08) | تنفيذ رهن سلم D |
| معاملات | [PV-008](../persistence-testing/transaction-test-specification.md) | موصف (§8) | PostgreSQL لاحقاً |
| عقود API | [PV-013](../persistence-testing/external-adapter-test-specification.md) + REP-008 | عقد /health قائم | توسيع بالنطاق |
| معمارية | [PV-019](../persistence-testing/architecture-test-suite.md) | اختباران قائمان + فاحص | — |
| انحدار أمني | [PV-017](../persistence-testing/security-regression-test-suite.md) | موصف (12 مجالاً) | تنفيذ رهن سلم D |
| عزل مستأجرين | [PV-016](../persistence-testing/tenant-isolation-test-specification.md) | موصف (TEN-T01..T07) | تنفيذ رهن سلم D |
| أداء حيث يلزم | [PV-018](../persistence-testing/performance-test-plan.md) | موصف (لا أهداف مختلقة) | NFRs معتمدة لاحقاً |

## التفاصيل التقنية

**الجسد القائم**: 5 ملفات/22 اختباراً فعالة (unit/application · unit/api · unit/domain · architecture×2) + مجلدا contract وintegration وfunctional معلنة فارغة — الناقص من شجرة §15: security وperformance وacceptance تنشأ بنطاقها المعتمد (D-42) — **لا اختبار إنتاج** (PV-002 حرفياً) — **التتبع**: كل صف يربط وثيقة PV (MVB-PH10.7.15) بدليلها القائم أو فجوتها — وفق حرفية §30 لـ10.7.15 ("PASS بأدلة فعلية لا بالمواصفة").

## الاعتماديات

[BIR-015](backend-quality-standards.md) · [PV-001..025](../persistence-testing/persistence-testing-strategy.md) · [ADR-108-014](../../decisions/ADR-108-014-integration-testing-strategy.md) · D-42.

## معايير القبول

- AC-18: متطلبات الاختبار قابلة للتتبع (المصفوفة أعلاه — 9 صفوف بمصدر ودليل).
- الحالة: Proposed — Pending Approval (بوابة §23).

## المراجع

MVB-PH10.8 §14.2 · §15 · PV · D-42.
