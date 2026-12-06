# ADR-111710: سياسة تدوير الأسرار (Secrets Rotation Policy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111710 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## السياق (Context)

§10.1: **"Rotate Secrets"** و**"Audit Secret Access"** و§10.5 الحوكمة الثمانية (Rotation Policy · Expiration Policy · Revocation Procedure · Emergency Recovery Procedure) — **والجسد**: صفر أسرار فعلي (لا rotation فعلية — §27: "إنشاء أو تدوير مفاتيح حقيقية" خارج النطاق) — والرباعية المنعّة السلفية (لا أرقام قبل الدراسة — لا flip).

## بيان المشكلة (Problem Statement)

أي سياسة تدوير وانتهاء تُعتمد؟

## محددات القرار (Decision Drivers)

المبادئ (Rotate · Audit) · الحوكمة الثمانية · Revocation/Expiration بالدورة الثمانية (§10.2) · §27 (لا تدوير فعلية).

## البدائل (Options Considered)

1. **أسرار دائمة بلا تدوير** — مرفوض: "Rotate Secrets" وExpiration Policy مطلبان — وCredential Leakage فئة حوادث معلنة.
2. **جدول تدوير رقمي فوري** — مرفوض: الرباعية المنعّة (لا قيم قبل اعتماد السياسة والمخاطر والمتطلبات التنظيمية — نمطاً).
3. **بلا سياسة** — مرفوض: Rotation Policy حق حوكمة معلن (§10.5).

## القرار (Decision) والمسوغة (Rationale)

سياسة **التدوير-الموثقة-غير-الرقمية**: دورة الحياة الثمانية (Creation → Storage → Authorization → Retrieval → Usage → Rotation → Revocation/Expiration → **Secure Disposal**) إطار كل سر — والجدول الزمني يحدد بسياسة التدوير المعتمدة بعد الأسرار الفعلية (المنعّة نمطاً) — وAudit Access وRevocation وEmergency Recovery إلزامية — التفصيل: [D-111709](../security/secrets-management-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: لا سر دائم بلا نهاية — الانكشاف محدود الزمن. سلبية: بلا أرقام — القيم بعد الاعتماد.

## العواقب التشغيلية (Operational Consequences)

صفر تدوير فعلية — التفعيل بالأسرار الحقيقية.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [D-111709](../security/secrets-management-specification.md).
