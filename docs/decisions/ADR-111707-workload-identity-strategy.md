# ADR-111707: استراتيجية هويات الأعباء (Workload Identity Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111707 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## السياق (Context)

§9.1 السلسلة (Backend API → Worker → External Integration) و§9.2 الخمسة والحرفية: **"يجب تفضيل الهويات قصيرة العمر والابتعاد عن Static Credentials طويلة العمر عندما تتوفر آلية أكثر أماناً"** — **والجسد الحي**: الخدمات الخمس بأسماء ثابتة حية (nexus-backend/celery/web — سلف CON) بلا هويات مصادقة (dev محلي — بلا JWT مؤقتاً — الجرد المثبت).

## بيان المشكلة (Problem Statement)

أي استراتيجية هويات أعباء تُعتمد؟

## محددات القرار (Decision Drivers)

الحرفية (قصيرة العمر — لا Static طويلة) · الخمسة (mTLS · Cloud Workload Identity · SPIFFE/SPIRE "عند الحاجة") · Weak Service Authentication خطر R-111705 · §27.

## البدائل (Options Considered)

1. **Static API Keys طويلة العمر** — مرفوض: الحرفية صريحة ("الابتعاد عن Static Credentials طويلة العمر") — وWeak Service Authentication خطر.
2. **SPIFFE/SPIRE فوراً** — مرفوض: "عند الحاجة إلى بنية هوية موزعة متقدمة" — وOver-Engineering نمطاً.
3. **بلا هويات** — مرفوض: "منع استخدام حسابات مشتركة غير قابلة للتتبع" (§9.3) — والتتبع مطلوب.

## القرار (Decision) والمسوغة (Rationale)

استراتيجية **الهويات-قصيرة-العمر-المتدرجة**: هوية مستقلة لكل خدمة (الخمس الحية نمطاً) — ومصادقة متبادلة عند أول تكامل خارجي (OAuth Client Credentials أو mTLS — الخمسة بالمستوى) — وقصر العمر مبدأ حاكم ("عندما تتوفر آلية أكثر أماناً") — والتفصيل: [D-111708](../security/workload-identity-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: لا اعتماديات ثابتة طويلة — التدوير قصير الأثر. سلبية: بلا هويات فعلية — dev محلي بلا مصادقة متبادلة (مجمد).

## العواقب التشغيلية (Operational Consequences)

compose الحي كما هو — التفعيل بالقرارات.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [D-111708](../security/workload-identity-specification.md).
