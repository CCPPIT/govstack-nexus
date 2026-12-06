# ADR-111702: استراتيجية بروتوكولات المصادقة (Authentication Protocol Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111702 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## السياق (Context)

§6.1 الطرق الثمانية (Password · MFA · Passkeys · TOTP · SSO · OAuth 2.0 · OIDC · Workload Identity) والحرفية: **"OAuth 2.0 ليس بروتوكول مصادقة بحد ذاته"** — **والجسد الحي**: AUTH_PASSWORD_VALIDATORS مفعّلة (base.py:75) وJWT مؤجل موثقاً (base.py:107) وpassword_hashing/policy حيتان بالوحدة (Clean Architecture).

## بيان المشكلة (Problem Statement)

أي بروتوكولات مصادقة تُعتمد وبأي ترتيب؟

## محددات القرار (Decision Drivers)

الحرفية (الفصل الدقيق — OAuth تفويض) · المتطلبات الثمانية (§6.2 — منع الصيغ القابلة للاسترجاع) · الجسد (المدققات الحية) · سلاسل Clean Architecture السلفية (لا flip).

## البدائل (Options Considered)

1. **OAuth 2.0 للمصادقة مباشرة** — مرفوض: الحرفية صريحة ("ليس بروتوكول مصادقة بحد ذاته") — OIDC طبقة الهوية.
2. **JWT فوراً** — مرفوض: الجرد الحي الموثق ("يضاف JWT في مرحلة المصادقة الفعلية") — التفعيل بالقرار والمرحلة.
3. **بلا استراتيجية** — مرفوض: الفئات الثمانية مقارنة معمارية — والمصادقة قلب المنصة الحكومية.

## القرار (Decision) والمسوغة (Rationale)

استراتيجية **الطبقات-المرتبة**: Password بسياسات قوية (المجسد فعلاً — المدققات) → MFA للحسابات الحساسة (مطلوبة حرفياً) → OIDC لتسجيل الدخول الموحد عند الـIdP (ADR-111701) → Workload Identity للخدمات (D-111708) — والفصل الحرفي (OAuth تفويض لا مصادقة) قيد دائم — التفصيل: [D-111703](../security/authentication-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: لا خلط البروتوكولات — المصادقة مسندة بالطبقات. سلبية: بلا MFA فعلية — بالتفعيل المؤجل.

## العواقب التشغيلية (Operational Consequences)

المدققات الحية كما هي — التوسع بالقرارات.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [D-111703](../security/authentication-specification.md).
