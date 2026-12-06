# ADR-111715: أمن WAF وEdge (WAF and Edge Security)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111715 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## السياق (Context)

§13.2: Web Application Firewall ضمن الضوابط العشرة — وحرفية سلفية §8.4 (تقييم WAF الستة — OWASP Threat Coverage · False Positive Management — D-111604 — لا flip) و§8.3 (لا Cache حساس دون سياسة — لا flip) — **والجسد**: صفر WAF منشور (§27: "نشر WAF" خارج النطاق — فحص آلي بلا WAF بالcompose) وصفر Edge فعلي (سلف 11.1.16).

## بيان المشكلة (Problem Statement)

أي استراتيجية WAF وEdge تُعتمد؟

## محددات القرار (Decision Drivers)

تقييم WAF الستة السلفي · المتطلبات التسعة (Rate Limiting · Request Size Limits · Access Logging) · سلاسل الأمن السلفية (OWASP نمطاً — لا flip) · §27.

## البدائل (Options Considered)

1. **WAF فوري بالpipeline** — مرفوض: §27 حرفياً ("نشر WAF" محظور) — والحرفية السلفية ("يجب تقييم WAF").
2. **WAF بلا ضبط False Positives** — مرفوض: "False Positive Management" ضمن التقييم الستة — والقطع الخاطئ يضر التوافر.
3. **بلا حماية Edge** — مرفوض: DDoS وRate Limiting متطلبات معلنة — ومنصة حكومية عالمية.

## القرار (Decision) والمسوغة (Rationale)

استراتيجية **WAF-المقيَّم-عند-الEdge**: التقييم الستة إطار القرار (OWASP Coverage أولاً) — والنشر عند أول Edge فعلي (بقرار Hosting المعتمد — سلف 11.1.16) — والمتطلبات التسعة قيود التشغيل (Rate Limiting وLogging أمني) — واتساق حرفيتي الحساسات والCache — التفصيل: [D-111713](../security/network-security-specification.md) وسلف [D-111604](../engineering/infrastructure/edge-infrastructure.md).

## العواقب الأمنية (Security Consequences)

إيجابية: طبقة هجومية أمامية عند التفعيل — بلا قطع خاطئ غير مُدار. سلبية: بلا WAF — التقييم والضبط لاحقاً.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — التفعيل بقرار Edge.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [D-111713](../security/network-security-specification.md).
