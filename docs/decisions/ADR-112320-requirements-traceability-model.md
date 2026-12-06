# ADR-112320: اعتماد نموذج تتبع المتطلبات (Requirements Traceability Model)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112320 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.23 — ضمن 11.1 |

## السياق (Context)

RTM-001..006 — **"جميع بنود التتبع حالة Pending Approval حتى الآن"** — والسجل المركزي: C-53/D-67 (count==1) — والسلاسل السلفية (لا flip).

## بيان المشكلة (Problem Statement)

هل تُرتبط المتطلبات بالأدلة بشكل موحد؟

## محددات القرار (Decision Drivers)

الحرفية (Pending حصراً) · RTM ×6 · السجل المركزي · Gate 1.

## البدائل (Options Considered)

1. **تغيير حالات RTM إلى Approved** — مرفوض: "جميع بنود التتبع حالة Pending Approval حتى الآن" حرفياً (no-flip).
2. **إهمال التتبع** — مرفوض: "لا يوجد نظام تتبع فعال بعد" حرفياً.
3. **النموذج بحالات Pending** — مقبول: الحرفية المعلنة.

## القرار (Decision) والمسوغة (Rationale)

اعتماد نموذج التتبع (السداسي) توثيقياً — والحالات Pending حصراً حرفياً — التفصيل: [../audits/requirements-traceability-matrix.md](../audits/requirements-traceability-matrix.md).

## العواقب الأمنية (Security Consequences)

إيجابية: لا flip حالات — الصدق الموثق. سلبية: التتبع توثيقي لا فعلي.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا flip.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../audits/requirements-traceability-matrix.md](../audits/requirements-traceability-matrix.md).
