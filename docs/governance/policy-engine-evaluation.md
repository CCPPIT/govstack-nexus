# Policy Engine Evaluation — تقييم محركات السياسات

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تقييم المحركات (D-112206 — §9) |
| **معرف الوثيقة** | MVB-PH11.1.22-D-112206 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.22 — ضمن 11.1 |

## الغرض

توثيق تقييم أدوات Policy as Code المرشحة — بجرد فعلي — **"لا يعني إدراج هذه الأدوات اعتماد أي منها. الاختيار النهائي يحتاج إلى تقييم توافق الأدوات وتكلفتها وصيانتها"** (§9.5 حرفياً).

## النطاق

المرشحون الأربعة · المقارنة ×6 · الحرفيتان · الجسد.

## التفاصيل التقنية

### 1) المرشحون (§9.1..9.4)

**Open Policy Agent (OPA)** (Policy Engine عام — استخداماته: Infrastructure Policy Evaluation · API Authorization · Kubernetes Admission Policies · CI/CD Policy Checks · Configuration Validation) · **Conftest** (يستخدم OPA للتحقق من ملفات الإعدادات: Terraform · Kubernetes Manifests · Docker Compose · YAML · JSON) · **HashiCorp Sentinel** (ضمن البيئات التي تستخدم منظومة HashiCorp المناسبة) · **Checkov** (Static Analysis لأخطاء التكوين الأمني في IaC) — وTerraform/OpenTofu Validation للتحقق من تكوين البنية.

### 2) المقارنة (§9.5 — الستة)

| Tool | Primary Purpose |
|---|---|
| OPA | General Policy Engine |
| Conftest | Configuration Policy Testing |
| Sentinel | Policy Enforcement in Supported HashiCorp Workflows |
| Checkov | IaC Security and Misconfiguration Scanning |
| Terraform Validation | Infrastructure Configuration Validation |
| OpenTofu Validation | Infrastructure Configuration Validation |

### 3) الحرفيتان والجسد

الإدراج لا اعتماد حرفياً — والاختيار النهائي يعتمد على مزود البنية التحتية والأدوات المعتمدة في المراحل السابقة (لا مزود معتمد سلفاً — D-111607 — لا flip) — و**صفر أدوات مثبتة** (لا opa ولا conftest ولا checkov ولا sentinel — فحص آلي بالvenv — §29 يحظر حرفياً) — وPolicy Engine: NOT SELECTED (حالة ختامية).

## الاعتماديات

[policy-as-code-architecture.md](policy-as-code-architecture.md) — D-112203 · [../finops/finops-architecture.md](../finops/finops-architecture.md) — نمط التقييم لا الاعتماد (سلف) · [automated-enforcement-boundaries.md](automated-enforcement-boundaries.md) — D-112222.

## معايير القبول

AC-07 (تقييم Policy Engines — المرشحون والمقارنة الستية والحرفيتان).

## المراجع

- [infrastructure-governance-architecture.md](infrastructure-governance-architecture.md) — D-112201 · [governance-adr-register.md](governance-adr-register.md) — D-112223 · قرار ADR-112204 وADR-112223.
