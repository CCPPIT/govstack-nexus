# Configuration Drift Management Plan — خطة إدارة انحراف الإعدادات

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | إدارة الانحراف (D-112212 — §14.1..14.4) |
| **معرف الوثيقة** | MVB-PH11.1.22-D-112212 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.22 — ضمن 11.1 |

## الغرض

توثيق اكتشاف انحراف الإعدادات وتصنيفه — بجرد فعلي.

## النطاق

التعريف والمثال · الفئات ×8 · المعمارية · الاستراتيجيات ×7.

## التفاصيل التقنية

### 1) التعريف والمثال (§14.1)

Configuration Drift هو حدوث اختلاف بين الحالة الفعلية للبنية التحتية والحالة المعتمدة والمحددة في مصدر الحقيقة — **ومثال المواصفة الحرفي**: قاعدة بيانات إنتاج عُرفت بحيث لا تسمح بالوصول العام ثم عدل إعدادها يدوياً للسماح بالوصول من الإنترنت — وهذا الاختلاف Drift وقد ينتج خطراً أمنياً.

### 2) الفئات (§14.2 — الثمانية)

| Drift Type | Example |
|---|---|
| Infrastructure Drift | تغيير حجم أو نوع مورد |
| Security Drift | تغيير سياسة Firewall |
| Network Drift | تغيير قواعد الشبكة |
| IAM Drift | إضافة صلاحية غير معتمدة |
| Database Drift | تغيير إعدادات قاعدة البيانات |
| Storage Drift | تغيير صلاحيات التخزين |
| Configuration Drift | تغيير إعدادات التطبيق |
| Policy Drift | تطبيق إصدار قديم من السياسة |

### 3) المعمارية والاستراتيجيات (§14.3/§14.4 — السبع)

Approved Configuration → Source of Truth → Expected State ← Actual Infrastructure → State Inspection → State Comparison → (No Drift → Compliance OK | Drift Found → Drift Classification → Risk Assessment → Remediation Plan → Authorization → Controlled Correction) — والاستراتيجيات: Scheduled State Inspection · IaC Plan Review · Cloud Configuration Monitoring · Configuration Snapshot Comparison · Security Posture Assessment · Manual Change Auditing · Event-Based Detection where supported — وR-112204 (Configuration Drift — High — Continuous Detection) بD-112224.

### 4) الجسد الفعلي

**Drift Detection: NOT CONFIGURED** (حالة ختامية — لا أدوات فحص ولا مراقبة تكوين — فحص آلي — §29 يحظر) — والبنية الحية الوحيدة (compose ×1) بمقارنة يدوية موثقة عند التغيير — والمعالجة بـ[drift-remediation-procedures.md](drift-remediation-procedures.md) (D-112213).

## الاعتماديات

[configuration-source-of-truth-matrix.md](configuration-source-of-truth-matrix.md) — D-112211 · [drift-remediation-procedures.md](drift-remediation-procedures.md) — D-112213 · [../engineering/infrastructure/infrastructure-monitoring-strategy.md](../engineering/infrastructure/infrastructure-monitoring-strategy.md) — سلف D-111613.

## معايير القبول

AC-13 (توثيق Configuration Drift — التعريف والمثال والفئات الثمانية) · AC-14 (تحديد Drift Detection Strategy — المعمارية والاستراتيجيات السبع).

## المراجع

- [drift-remediation-procedures.md](drift-remediation-procedures.md) — D-112213 · [infrastructure-governance-architecture.md](infrastructure-governance-architecture.md) — D-112201 · قرار ADR-112212.
