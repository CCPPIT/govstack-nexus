# ADR-111709: اختيار مدير الأسرار (Secrets Manager Selection)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111709 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## السياق (Context)

§10.3 المرشحون الأربعة (HashiCorp Vault · OpenBao · Cloud Secrets Manager · Kubernetes Secrets "مع الحاجة إلى حماية إضافية") والحرفية: **"لا يُعتبر تخزين الأسرار في Kubernetes Secrets وحده ضماناً كافياً لحمايتها"** — **والجسد الحي**: صفر Secrets Manager (لا Vault ولا OpenBao — فحص آلي — §27: "إنشاء Vault أو Secrets Manager" خارج النطاق) وقاعدة الصفر السلفية الحية (security-standards.md — "لا سر داخل Git أبداً").

## بيان المشكلة (Problem Statement)

أي مدير أسرار يُعتمد؟

## محددات القرار (Decision Drivers)

الحرفية (K8s وحده لا يكفي) · المبادئ الثمانية (Centralized Management · Rotation · Audit) · Hardcoded Secrets خطر Critical (R-111701) · §27.

## البدائل (Options Considered)

1. **Vault/OpenBao فوراً** — مرفوض: §27 حرفياً ("إنشاء Vault أو Secrets Manager" محظور) — والقرار PENDING نمطاً.
2. **Kubernetes Secrets وحده** — مرفوض: الحرفية صريحة ("لا يُعتبر... ضماناً كافياً") — و"مع الحاجة إلى حماية إضافية".
3. **أسرار متفرقة بلا مركز** — مرفوض: "Use Centralized Secrets Management" وHardcoded Secrets خطر Critical.

## القرار (Decision) والمسوغة (Rationale)

تأجيل **الاختيار** بقرار معتمد (المرشحون الأربعة بالتقييم — Vault/OpenBao نمطاً الأدوات المستقلة والCloud نمطاً المدارة) — **والجسد الحي المجمد نمطاً معتمداً**: قاعدة الصفر والقوالب الآمنة والفحص المستمر (سلف المرحلة 10 وCFG-006 وD-111514 — لا flip) — والفصل البيئي (§10.4 — لا إعادة استخدام Production) — التفصيل: [D-111709](../security/secrets-management-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: الأسرار مركزية عند التبنّي — لا فرادى. سلبية: بلا مدير — القوالب والفصل الحي نمط الانتقال.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — التبني بقرار واعتماد.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [D-111709](../security/secrets-management-specification.md).
