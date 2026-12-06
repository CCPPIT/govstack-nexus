# ADR-112003: اعتماد تصنيف الخدمات الحيوية (Critical Service Classification)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112003 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.20 — ضمن 11.1 |

## السياق (Context)

الخدمات الثمانية بالتصنيف المعلن (Identity & Access وAudit & Governance Critical ×2) — **"هذا تصنيف أولي مقترح، ويجب التحقق منه مع أصحاب الأعمال والجهات الحكومية"** — والجسد: الخدمات التصورية مقابلة بالجرد الحي المحدود (identity_access الحية — وبقية الخدمات غير منفذة).

## بيان المشكلة (Problem Statement)

هل يُعتمد التصنيف الأولي أم يؤجل للتحقق؟

## محددات القرار (Decision Drivers)

الحرفية (تصنيف أولي) · الاتساق السلفي (AST-007/009 حيتان — D-111802) · الجسد الحي · Gate 1.

## البدائل (Options Considered)

1. **اعتماد التصنيف نهائياً** — مرفوض: "تصنيف أولي مقترح" و"يجب التحقق" حرفياً.
2. **إهمال التصنيف** — مرفوض: ترتيب الاستعادة يتطلب أولويات (§3.2).
3. **اعتماد التصنيف الأولي مؤقتاً** — مقبول: إطار مرجعي حتى التحقق الحكومي.

## القرار (Decision) والمسوغة (Rationale)

اعتماد التصنيف الأولي (الثمانية بدرجاتها) كإطار مرجعي مؤقت — والاعتماد النهائي بعد التحقق مع أصحاب الأعمال — التفصيل: [../resilience/critical-business-services-catalog.md](../resilience/critical-business-services-catalog.md).

## العواقب الأمنية (Security Consequences)

إيجابية: الأولوية للوصول والسجلات الحيتان متسقة مع الأصول الحية. سلبية: التصنيف غير معتمد نهائياً.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا خدمات منفذة أصلاً.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../resilience/critical-business-services-catalog.md](../resilience/critical-business-services-catalog.md).
