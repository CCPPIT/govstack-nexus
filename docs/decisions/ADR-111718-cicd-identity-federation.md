# ADR-111718: اتحاد هويات CI/CD (CI/CD Identity Federation)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111718 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## السياق (Context)

§17.2: **"يجب تفضيل Workload Federation أو آليات المصادقة قصيرة العمر عند دعمها، بدلاً من تخزين Cloud Credentials ثابتة وطويلة العمر في متغيرات Pipeline"** — **والجسد الحي**: ci.yml الوحيد الحي (سلف CON/الأتمتة المجمدة — بلا Cloud Credentials أصلاً — فحص آلي صفر secrets) وسلاسل CI السلفية (D-111414 — الفصل الخماسي والLeast Privilege — لا flip).

## بيان المشكلة (Problem Statement)

أي نموذج هوية CI/CD يُعتمد؟

## محددات القرار (Decision Drivers)

الحرفية (Federation بدلاً من الثابتة) · الضوابط العشرة (Artifact Integrity · Deployment Approval) · Compromised CI Credentials تهديد سلفي (§16.3 — Least Privilege — لا flip) · §27 (لا Cloud Credentials أصلاً).

## البدائل (Options Considered)

1. **Cloud Credentials بvariables الـPipeline** — مرفوض: الحرفية صريحة ("بدلاً من تخزين Cloud Credentials ثابتة وطويلة العمر") — وCompromised CI Credentials تهديد معلن.
2. **بلا هوية للأبد** — مرفوض: النشر المستقبلي يحتاج مصادقة مستهدفة — وDeployment Approval متطلب.
3. **Federation فوري** — مرفوض: بلا Cloud أصلاً (§27) — والتقرير بعد Hosting.

## القرار (Decision) والمسوغة (Rationale)

نموذج **الاتحاد-قصير-العمر**: Workload Federation نمطاً عند أول اعتماد Cloud (الحرفية) — والهوية قصيرة العمر لكل Pipeline بلا أسرار ثابتة — والصلاحيات الأقل والفصل (سلفياً) والArtifact Integrity والApproval قبل النشر — والتفصيل: [D-111717](../security/cicd-security-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: اختراق Pipeline لا يعطي مفاتيح دائمة — نطاق الانفجار محدود. سلبية: بلا Federation — لا Cloud أصلاً.

## العواقب التشغيلية (Operational Consequences)

ci.yml الحي كما هو (بلا credentials — الجرد) — التفعيل بالاعتماد السحابي.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [D-111717](../security/cicd-security-specification.md).
