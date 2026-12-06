# ADR-111701: اختيار مزود الهوية (Identity Provider Selection)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111701 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## السياق (Context)

§5.2 المرشحون الأربعة (Keycloak · Authentik · Managed Identity Provider · Cloud-native IAM) — **"قرار الاختيار: PENDING APPROVAL"** — و**"يجب تقييم التوافق مع OIDC وOAuth 2.0 وSAML 2.0 بحسب حالات الاستخدام الفعلية"** — **والجسد الحي**: JWT مؤجل موثقاً بالsettings ("يضاف JWT في مرحلة المصادقة الفعلية" — base.py:107) وidentity_access الوحدة الحية (DDD).

## بيان المشكلة (Problem Statement)

أي مزود هوية مركزي يُعتمد؟

## محددات القرار (Decision Drivers)

الحرفية (PENDING · التوافق بالحالات الفعلية) · المبادئ (Zero Trust · Least Privilege) · الجسد (المصادِقات الافتراضية) · §27 (ربط Identity Provider محظور).

## البدائل (Options Considered)

1. **Keycloak فوراً** — مرفوض: "قرار الاختيار: PENDING APPROVAL" حرفياً و§27.
2. **Cloud-native IAM حصراً** — مرفوض: بلا مزود سحابة معتمد (سلف 11.1.16 — PENDING) — والارتباط المبكر.
3. **بلا IdP للأبد** — مرفوض: SSO وMFA والFederation متطلبات معلنة (§5.2) — والمنصة حكومية.

## القرار (Decision) والمسوغة (Rationale)

تأجيل **الاختيار** بقرار معتمد بعد حالات الاستخدام الفعلية وقرارات Hosting (المرشحون الأربعة متساوون تقييمياً بالبروتوكولات الثلاثة) — والجسد الحي (المصادِقات الافتراضية وidentity_access المحلية) مجمد نمطاً حتى القرار — التفصيل: [D-111702](../security/iam-architecture.md).

## العواقب الأمنية (Security Consequences)

إيجابية: الاختيار مسند بالحالات الفعلية — لا ارتباط مبكر. سلبية: بلا MFA/SSO فعلية — مؤجلة موثقاً.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — التأسيس بعد القرار والاعتماد.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [D-111702](../security/iam-architecture.md).
