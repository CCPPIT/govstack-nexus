# ADR-111703: سياسة MFA ومفاتيح المرور (MFA and Passkeys Policy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111703 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## السياق (Context)

§6.1: MFA — **"مطلوبة للحسابات الحساسة"** وPasskeys — **"خيار قوي مقاوم للتصيد"** وTOTP — "بديل أو عامل إضافي" — و§8: **"MFA إلزامي للعمليات الحساسة"** (PAM) — **والجسد**: صفر MFA فعلي (لا IdP ولا حسابات — §27: "تفعيل MFA على حسابات فعلية" خارج النطاق).

## بيان المشكلة (Problem Statement)

أي سياسة MFA/Passkeys تُعتمد؟

## محددات القرار (Decision Drivers)

الحرفية (مطلوبة للحساسة · إلزامي للعمليات الحرجة) · Passkeys مقاومة التصيد · Identity Compromise خطر Critical (R-111703 — MFA and Risk-Based Controls) · §27.

## البدائل (Options Considered)

1. **MFA اختيارية** — مرفوض: "مطلوبة للحسابات الحساسة" و"إلزامي للعمليات الحساسة" حرفياً — وIdentity Compromise خطر Critical.
2. **SMS OTP كعامل أساسي** — مرفوض: قابلية الاعتراض — وPasskeys "خيار قوي مقاوم للتصيد" المفضل معمارياً.
3. **بلا سياسة** — مرفوض: SEC-001 (Identity Protection) هدف معلن.

## القرار (Decision) والمسوغة (Rationale)

سياسة **MFA-الإلزامية-المتدرجة**: إلزامية للحسابات الإدارية والحساسة والعمليات الحرجة (PAM) — وPasskeys الخيار الأول عند دعم الـIdP (مقاومة التصيد) وTOTP بديلاً — والتفعيل بعد القرار والاعتماد (§27) — التفصيل: [D-111703](../security/authentication-specification.md) و[D-111707](../security/pam-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: طبقة هوية ثانية قسرية للحساسة — تخفيف Identity Compromise. سلبية: عبء مستخدم إضافي — مقصود للحساسات.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء الآن — التفعيل بIdP المعتمد.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [D-111703](../security/authentication-specification.md).
