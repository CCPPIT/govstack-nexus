# ADR-111604: استراتيجية بنية Edge (Edge Infrastructure Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111604 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §28) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.16 — ضمن 11.1 |

## السياق (Context)

§8.1 المكونات السبعة (DNS · CDN · WAF · DDoS Protection · TLS Termination · Reverse Proxy · Load Balancer) و§8.2 المتطلبات التسعة واستراتيجيتا CDN وWAF — **والحرفية الحاكمة: "لكن يجب عدم تخزين بيانات المستخدمين أو البيانات الحكومية الحساسة في CDN Cache دون سياسة واضحة"** — **والجسد**: صفر Edge فعلي (لا DNS ولا TLS Certificates — §27 حرفياً).

## بيان المشكلة (Problem)

أي استراتيجية Edge تُعتمد بلا حماية بيانات؟

## محددات القرار (Decision Drivers)

الحرفية (لا Cache حساس دون سياسة) · المتطلبات التسعة (Secure TLS · Rate Limiting · Logging) · تقييم WAF الستة · §27.

## البدائل (Options)

1. **CDN لكل المحتوى** — مرفوض: الحرفية صريحة ("عدم تخزين بيانات المستخدمين أو البيانات الحكومية الحساسة في CDN Cache دون سياسة واضحة").
2. **DNS وTLS فعليان الآن** — مرفوض: §27 ("إعداد DNS فعلي" و"إصدار TLS Certificates" خارج النطاق).
3. **بلا Edge أصلاً للأبد** — مرفوض: منصة عالمية تحتاج دخولاً محمياً — التصميم مطلوب.

## القرار المقترح (Proposed Decision)

استراتيجية **Edge-المحمي-المقيَّد**: الأنماط السبعة إطار الدخول (Reverse Proxy وTLS Termination أولاً ثم CDN للPublic حصراً وWAF بالتقييم الستة) — والحرفية قيد مطلق على الCache — وStatic Assets الحية بنمط Next.js (سلف الواجهة) مرشحة CDN عند أول نشر — والتفصيل: [D-111604](../engineering/infrastructure/edge-infrastructure.md).

## العواقب (Consequences)

إيجابية: الدخول محمي بالتصميم — لا Cache غير منضبط. سلبية: بلا Edge فعلي — التفعيل بنطاق حقيقي.

## المخاطر (Risks)

Public Network Exposure (§26) — الحماية والتصميم تعالجان.

## الأثر الأمني (Security Impact)

Secure TLS Configuration وDDoS Assessment وAccess Logging — قيود الدخول.

## الأثر التشغيلي (Operational Impact)

صفر أعباء — التنفيذ بعد Hosting.

## الأثر على الاختبار (Testing Impact)

Rate Limits والCache سلوكيات اختبار مستقبلية — نمط العقود.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §28). — التفصيل: [D-111604](../engineering/infrastructure/edge-infrastructure.md).
