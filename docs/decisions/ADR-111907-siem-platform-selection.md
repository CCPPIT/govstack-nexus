# ADR-111907: تأجيل اختيار منصة SIEM (SIEM Platform Selection)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111907 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## السياق (Context)

المرشحون الخمسة (Wazuh · Elastic Security · Splunk Enterprise Security · Microsoft Sentinel · Google Security Operations) والمعايير العشرية — **"SIEM Selection Status: PENDING APPROVAL"** — **"اختيار المنصة يعتمد على التكلفة، وحجم الأحداث، ومكان استضافة البيانات، والقدرات التشغيلية، ومتطلبات سيادة البيانات الحكومية"** — والجسد: صفر SIEM مثبتة (فحص آلي).

## بيان المشكلة (Problem Statement)

هل تُعتمد منصة SIEM الآن أم يؤجل الاختيار؟

## محددات القرار (Decision Drivers)

الحرفيتان (PENDING APPROVAL · معايير الاختيار الخمسية) · خارج النطاق ("شراء SIEM" و"نشر Wazuh أو Splunk أو Sentinel" — §30 حرفياً) · لا Cloud معتمد.

## البدائل (Options Considered)

1. **نشر Wazuh مفتوح المصدر فوراً** — مرفوض: "نشر Wazuh" حرفياً خارج النطاق (§30).
2. **Microsoft Sentinel بلا سحابة معتمدة** — مرفوض: لا Cloud معتمد سلفاً (D-111607 — لا flip).
3. **تأجيل الاختيار بالمعايير العشرية** — مقبول: التقييم موثق والاختيار بعد الحجم والسيادة.

## القرار (Decision) والمسوغة (Rationale)

تأجيل اختيار منصة SIEM بقرار معتمد بعد تقييم الحجم والاستضافة والسيادة — والمرشحون الخمسة والمعايير العشرية موثقون — التفصيل: [../security-operations/siem-evaluation.md](../security-operations/siem-evaluation.md).

## العواقب الأمنية (Security Consequences)

إيجابية: الاختيار مسند بالمتطلبات الفعلية والسيادة. سلبية: SIEM: NOT SELECTED — بلا ربط وتحليل فعلي.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا شراء ولا نشر — الفحص الآلي يثبت الصفر الأدواتي.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-operations/siem-evaluation.md](../security-operations/siem-evaluation.md).
