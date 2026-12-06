# ADR-111510: استراتيجية النشر (Deployment Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111510 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §24 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## السياق (Context)

§12.1 الخمسة (Recreate · Rolling · Blue-Green · Canary · Feature Flags) والحرفية: **"هذه الاستراتيجيات خيارات تقييمية، ولا ينبغي اعتماد إحداها دون معرفة البنية التحتية ومتطلبات Availability"** — والتوصية التأسيسية (§12.2): **"ابدأ بتصميم Deployment بسيط"** و**"تجنب إدخال Kubernetes دون مبرر"** — والجسد: صفر نشر (§28 — Deployment Execution: NOT AUTHORIZED) وcompose ×1 الحي.

## بيان المشكلة (Problem)

أي استراتيجية نشر تُعتمد بلا تضخيم؟

## محددات القرار (Decision Drivers)

الحرفية (التقييمية — بلا معرفة البنية لا اعتماد) · التوصية (بسيط · لا Kubernetes بلا مبرر) · المتطلبات التسعة (§12.3) · §28.

## البدائل (Options)

1. **Kubernetes فوراً** — مرفوض: التوصية حرفياً ("تجنب إدخال Kubernetes دون مبرر") — وOver-Engineered CI/CD (§27).
2. **Blue-Green/Canary فوراً** — مرفوض: "خيارات تقييمية، ولا ينبغي اعتماد إحداها دون معرفة البنية التحتية" — Stage 5 (§30).
3. **بلا استراتيجية** — مرفوض: CD-006 هدف معلن — والنشر المستقبلي يحتاجها.

## القرار المقترح (Proposed Decision)

استراتيجية **النشر-البسيط-المرتيب**: Recreate نمطاً البداية (التوصية — "تصميم Deployment بسيط") فوق Docker الحي (compose ×1 — بلا Kubernetes) — وقيّم Docker Deployment أولاً (التوصية) — ومتطلبات النشر التسعة إطار القبول (Health Checks حية فعلاً بنمط compose) — والانتقال (Rolling ثم Blue-Green/Canary) بقرارات معتمدة عند بلوغ Availability الموثقة (Stage 4/5 — §30) — التفصيل: [D-111508](../engineering/development-environment/cicd/deployment-architecture.md).

## العواقب (Consequences)

إيجابية: بلا تعقيد مبكر — البداية بسيطة قابلة للتطور. سلبية: بلا نشر — التفعيل بالتدرج والموافقات.

## المخاطر (Risks)

Over-Engineered CI/CD (§27) — "Progressive Adoption" تعالج حرفياً.

## الأثر الأمني (Security Impact)

Deployment Authorization أول المتطلبات — بلا نشر بلا إذن.

## الأثر التشغيلي (Operational Impact)

compose الحي نمط التشغيل المحلي — الإنتاج بقرارات.

## الأثر على الاختبار (Testing Impact)

Post-Deployment Testing بالمتطلبات — والSmoke المستقبلي (D-111515).

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111508](../engineering/development-environment/cicd/deployment-architecture.md).
