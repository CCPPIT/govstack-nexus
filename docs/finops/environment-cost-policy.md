# Environment Cost Policy — سياسة تكاليف البيئات

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سياسة البيئات (D-112113 — §15) |
| **معرف الوثيقة** | MVB-PH11.1.21-D-112113 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.21 — ضمن 11.1 |

## الغرض

توثيق فصل تكاليف البيئات واستراتيجيتها — بجرد فعلي — **"لا يجوز إيقاف موارد DR أو النسخ الاحتياطية الضرورية بهدف تخفيض التكلفة دون مراجعة أثر ذلك على RTO/RPO"** (§15 حرفياً).

## النطاق

البيئات السبع · الاستراتيجيات · الحد الحرفي · الجسد.

## التفاصيل التقنية

### 1) البيئات واستراتيجياتها (§15 — السبع)

| Environment | Cost Strategy |
|---|---|
| Local | Minimal Local Resources |
| Development | Controlled Shared Resources |
| Testing | Ephemeral Resources where feasible |
| CI | Usage-Optimized Runners |
| Staging | Production-Like Only Where Needed |
| Production | Reliability and Security First |
| DR | Cost Based on Approved Recovery Model |

### 2) الحد الحرفي والاتساق

- **موارد DR والنسخ الضرورية لا تُوقف تخفيضاً دون مراجعة أثر RTO/RPO حرفياً** — واتساقاً مع "RTO and RPO must be business-driven, not arbitrarily selected" ([../resilience/rto-rpo-requirements-matrix.md](../resilience/rto-rpo-requirements-matrix.md) — D-112005 — لا flip) وعزل بيئة DR ([../resilience/dr-environment-isolation-specification.md](../resilience/dr-environment-isolation-specification.md) — D-112018 — DR Infrastructure: NOT DEPLOYED).
- Production استراتيجيتها "Reliability and Security First" — اتساقاً مع "Reliability Must Not Be Sacrificed for Savings" (§34 حرفياً).

### 3) الجسد الفعلي

- **Local/Development حيتان فعلياً**: compose محلي ×1 بخمس خدمات nexus-* (فحص آلي) — Minimal/Controlled مطبقة واقعياً.
- **CI حي**: ci.yml الوحيد على GitHub-hosted runners — Usage-Optimized افتراضياً (فحص آلي — لا runners ذاتية).
- **Testing/Staging/Production/DR غير موجودة** (فحص آلي — لا بيئات سحابية — §32 يحظر "تشغيل موارد Cloud" حرفياً) — والسلف: [../engineering/infrastructure/environment-provisioning.md](../engineering/infrastructure/environment-provisioning.md) (D-111608).

## الاعتماديات

[../engineering/infrastructure/environment-provisioning.md](../engineering/infrastructure/environment-provisioning.md) — سلف D-111608 · [../resilience/rto-rpo-requirements-matrix.md](../resilience/rto-rpo-requirements-matrix.md) — D-112005 · [budget-governance-policy.md](budget-governance-policy.md) — D-112114.

## معايير القبول

AC-13 (تحديد Environment Cost Policy — البيئات السبع والاستراتيجيات والحد الحرفي).

## المراجع

- [finops-architecture.md](finops-architecture.md) — D-112101 · [../resilience/dr-environment-isolation-specification.md](../resilience/dr-environment-isolation-specification.md) — D-112018 · قرار ADR-112113.
