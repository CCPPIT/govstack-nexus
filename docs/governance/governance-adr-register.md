# سجل قرارات الحوكمة — Governance ADR Register

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل قرارات 11.1.22 (D-112223 — §25) |
| **معرف الوثيقة** | MVB-PH11.1.22-D-112223 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.22 — ضمن 11.1 |

## الغرض

توثيق سجل قرارات الحوكمة وPolicy as Code وإدارة الانحراف — بجرد فعلي.

## النطاق

القرارات ×24 · القالب · الجسد.

## التفاصيل التقنية

### 1) القرارات (§25 — ADR-112201..112224 بالجدول)

Infrastructure Governance Model · Governance Hierarchy · Policy as Code Architecture · Policy Engine Selection · Policy Classification · Policy Enforcement Model · IaC Governance Standards · Infrastructure Compliance Model · Infrastructure Control Catalog · Configuration Governance · Source of Truth Strategy · Configuration Drift Detection · Drift Remediation Governance · Change Management Model · Exception Management · Policy Testing Strategy · Compliance Evidence Architecture · Governance Reporting · Governance KPI Model · Government Tenant Governance · Policy Versioning Strategy · Automated Enforcement Boundaries · Governance Technology Selection · Audit and Evidence Retention — **والقرارات المحورية الثلاثية**: ADR-112201 (نموذج الحوكمة) · ADR-112203 (معمارية PaC) · ADR-112223 (اختيار التقنيات — تأجيل).

### 2) الجسد والحرفية

24 قراراً بمجلد decisions — **النقطة الفارقة الثانية عشرة على التوالي: سلسلة §25 ADR-112201..112224 حرة بلا إزاحة** — تمايز فعلي عن القديمة الخماسية الستية ADR-11220..11225 ×6 (supply-chain governance — 11.1.9) — 1122 ≠ 112201 — والفاحص يفصل بالنمطين الثلاثة (سداسية جديدة `^ADR-1122\d{2}-` ×24 · خماسية قديمة `^ADR-1122\d-` ×6 · أربعية قديمة ×0) — والقالب الثماني بكل قرار — والسجل بلا نتائج تنفيذية — وصفر أدوات مثبتة (فحص آلي — §29 يحظر).

## الاعتماديات

[../engineering/infrastructure/adr-register.md](../engineering/infrastructure/adr-register.md) — سجل الحوكمة السلفي (D-111619) · [../finops/finops-adr-register.md](../finops/finops-adr-register.md) — سجل 11.1.21 · قرار ADR-112201..112203.

## معايير القبول

AC-25 (تسجيل Architecture Decisions — الأربعة والعشرون بالقالب الثماني).

## المراجع

- [../../docs/decisions/](../../docs/decisions/) — السجل الفعلي · [governance-risk-register.md](governance-risk-register.md) — D-112224 · قرارات ADR-112201..112203.
