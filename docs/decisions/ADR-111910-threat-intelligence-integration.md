# ADR-111910: تأجيل تكامل الاستخبارات التهديدية (Threat Intelligence Integration)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111910 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## السياق (Context)

المصادر السبعة والفئات الستة والمتطلبات الستة — **"عدم حظر موارد تلقائياً دون سياسة معتمدة"** — والمرجعان السلفيان (MITRE ATT&CK وATLAS — D-111909/D-111821) — والجسد: صفر تكاملات ومخزون IoC فارغ.

## بيان المشكلة (Problem Statement)

هل تُدمج الاستخبارات التهديدية الآن أم يؤجل التكامل؟

## محددات القرار (Decision Drivers)

الحرفية (لا حظر آلي بلا سياسة) · خارج النطاق ("إنشاء تكاملات Threat Intelligence فعلية" — §30 حرفياً) · المصادر الحكومية حساسة السيادة.

## البدائل (Options Considered)

1. **ربط MISP وتغذية الحظر آلياً** — مرفوض: التكامل خارج النطاق و"عدم حظر موارد تلقائياً دون سياسة معتمدة" حرفياً.
2. **إهمال الاستخبارات كلياً** — مرفوض: فهم TTPs شرط اكتشاف مطلع.
3. **توثيق المصادر والمتطلبات وتأجيل التكامل** — مقبول: التقييم جاهز والتكامل بعد سياسة معتمدة.

## القرار (Decision) والمسوغة (Rationale)

توثيق المصادر والفئات والمتطلبات — وتأجيل أي تكامل فعلي بقرار معتمد بعد سياسة الاستخبارات (Threat Intelligence Policy — D-111920) — التفصيل: [../security-operations/threat-intelligence-integration.md](../security-operations/threat-intelligence-integration.md).

## العواقب الأمنية (Security Consequences)

إيجابية: أي تكامل مستقبلي محكوم بموثوقية المصادر وصلاحية المؤشرات. سلبية: بلا IoCs فعلية — تقييم يدوي موثق.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا تكاملات — الفحص الآلي يثبت الصفر.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-operations/threat-intelligence-integration.md](../security-operations/threat-intelligence-integration.md).
