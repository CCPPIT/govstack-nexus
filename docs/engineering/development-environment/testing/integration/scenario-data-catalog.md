# كتالوج سيناريوهات البيانات — Scenario Data Catalog

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | كتالوج السيناريوهات (D-111305 — §7 و§20) |
| **معرف الوثيقة** | MVB-PH11.1.13-D-111305 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## الغرض

توثيق بيانات السيناريوهات المتكاملة (§7) — **"Scenario-Based Test Data هي بيانات تمثل سيناريو أعمال متكاملاً بدلاً من سجلات منفردة"** — وسيناريوهات التكامل الممثلة (§20) — بجرد فعلي.

## النطاق

مكونات السيناريو · كتالوج TD-012 · سيناريوهات INT-012.

## التفاصيل التقنية

### 1) مكونات السيناريو النموذجي (§7.1 — Provider Submission — العشرة)

Test Provider · Test Organization · Building Block · Software Product · Product Version · Documentation · Submission · Compliance Assessment · Reviewer Decision · Expected Workflow State.

### 2) كتالوج السيناريوهات (§7.2 — TD-001..012)

TD-001 New Provider Onboarding · TD-002 Product Submission · TD-003 Missing Documentation · TD-004 Compliance Passed · TD-005 Compliance Failed · TD-006 Changes Requested · TD-007 Product Approved · TD-008 Product Published · TD-009 Unauthorized Provider · TD-010 Duplicate Submission · TD-011 External Service Failure · TD-012 Concurrent Review — والحرفية: **"يجب ربط هذه السيناريوهات بمتطلبات الأعمال المعتمدة عند توفرها"** — والتقاطع الحرفي مع الرحلات العشر (E2E-001..010 — D-111210 السلفي: TD-001..008 ترسم رحلات E2E وTD-009 unauthorized = Unauthorized Access وTD-011/012 حالات §18.2).

### 3) سيناريوهات التكامل (§20 — INT-001..012)

INT-001 Provider Registration (Backend + Test DB) · INT-002 Product Submission (+Storage) · INT-003 Identity Verification (+Mock Identity) · INT-004 Registry Lookup (+Mock Registry) · INT-005 Payment Confirmation (+Mock Payment) · INT-006 Notification Delivery (+Mock Messaging) · INT-007 Workflow Transition (+DB) · INT-008 Webhook Processing (Mock Provider + Backend) · INT-009 Document Retrieval (+Storage) · INT-010 External Provider Timeout (+Mock Service) · INT-011 Duplicate Event Processing (+Webhook Simulator) · INT-012 Full Service Composition (Multiple Adapters) — **"يتم اعتماد السيناريوهات النهائية وفق نطاق المنتج ومتطلبات الأعمال"** — والجسد: صفر تنفيذ (§27 — وINT-012 مرشح الواجهات المعمارية الحية adapters ×4 بجرد فعلي).

## الاعتماديات

[e2e-testing-specification.md](../e2e-testing-specification.md) — D-111210 (الرحلات العشر) · [mock-services-architecture.md](mock-services-architecture.md) — D-111306 · قرار ADR-111305.

## معايير القبول

AC-06 (تحديد Scenario-Based Data) — الكتالوجان TD-012 وINT-012 بالحرفية.

## المراجع

- [govstack-simulator-specification.md](govstack-simulator-specification.md) — D-111308 · [phase-readiness-report.md](phase-readiness-report.md) — §26 · قرار ADR-111305.
