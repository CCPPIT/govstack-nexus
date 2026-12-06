# Configuration Source of Truth Matrix — مصفوفة مصادر الحقيقة

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مصادر الحقيقة (D-112211 — §13.3) |
| **معرف الوثيقة** | MVB-PH11.1.22-D-112211 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.22 — ضمن 11.1 |

## الغرض

توثيق مصدر موثوق لكل نوع إعداد — بجرد فعلي — **"يجب تحديد مصدر موثوق لكل نوع إعداد"** (§13.3 حرفياً).

## النطاق

المصفوفة ×8 · الحد الحرفي · الجسد الحي.

## التفاصيل التقنية

### 1) المصفوفة (§13.3 — الثمانية)

| Configuration | Proposed Source of Truth |
|---|---|
| Application Code | Git Repository |
| Infrastructure | Approved IaC Repository |
| Dependencies | Lockfiles |
| API Contracts | Versioned API Contracts |
| Environment Schema | Configuration Documentation |
| Secrets | Approved Secrets Manager |
| Policies | Version-Controlled Policy Repository |
| Deployment Artifacts | Approved Artifact Registry |

### 2) الحد الحرفي

**"الأسرار لا تُخزن في Git حتى لو كان المستودع خاصاً"** (§13.3 حرفياً) — اتساقاً مع السلف ("يجب التعامل مع الأسرار ومفاتيح التشفير بطريقة مستقلة وآمنة، وعدم وضعها في نسخ احتياطية عادية غير محمية" — D-112010 resilience — لا flip) والفحص الآلي الدائم (صفر *.pem/*.key/*.p12 — لا flip).

### 3) الجسد الحي

- **Dependencies → Lockfiles حي فعلاً**: pnpm-lock.yaml 2946 سطراً (فحص آلي — لا flip).
- **Application Code → Git Repository حي فعلاً**: المستودع الحي سلفاً (لا flip).
- **API Contracts → Versioned API Contracts حي فعلاً**: العقود الحية سلفاً (لا flip).
- **Infrastructure → Approved IaC Repository توثيقي**: صفر *.tf (فحص آلي — §29 يحظر إنشاء IaC Files) · **Secrets → Approved Secrets Manager توثيقي** (لا Secrets Manager فعلي — المخزن السلفي التصوري — لا flip) · **Policies → Version-Controlled Policy Repository توثيقي** (docs/governance/ هذه المرحلة — والمعمارية السلفية governance/policies) · **Artifacts → Approved Artifact Registry توثيقي** (سلف D-111503 — لا flip).

## الاعتماديات

[configuration-governance-specification.md](configuration-governance-specification.md) — D-112210 · [../engineering/infrastructure/iac-state-management-policy.md](../engineering/infrastructure/iac-state-management-policy.md) — سلف D-111611 · [../security/key-management-specification.md](../security/key-management-specification.md) — سلف مفاتيح التشفير.

## معايير القبول

AC-12 (تحديد Source of Truth — المصفوفة الثمانية والحد الحرفي والجسد الحي الثلاثي).

## المراجع

- [configuration-drift-management-plan.md](configuration-drift-management-plan.md) — D-112212 · [infrastructure-governance-architecture.md](infrastructure-governance-architecture.md) — D-112201 · قرار ADR-112211.
