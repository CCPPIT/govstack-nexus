# ADR-111719: تكامل SIEM والمراقبة الأمنية (SIEM and Security Monitoring)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111719 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## السياق (Context)

§18.3: **"دراسة تكامل سجلات الأمن مع SIEM عند الحاجة"** والمرشحون الأربعة (Wazuh · OpenSearch Security Analytics · Microsoft Sentinel · Cloud-native SIEM) و**"يجب تحديد متطلبات الاحتفاظ بالسجلات، وسلامتها، وصلاحيات الوصول إليها وفق المتطلبات الحكومية المعمول بها"** — **والجسد**: صفر SIEM مثبت (§27: "تثبيت SIEM" خارج النطاق) والسجلات الحية النظيفة (LDW-008 — لا flip).

## بيان المشكلة (Problem Statement)

أي نموذج SIEM ومراقبة أمنية يُعتمد؟

## محددات القرار (Decision Drivers)

الحرفية (دراسة عند الحاجة — بالحكومية) · الأحداث الحادية عشرية (§18.1) والمتطلبات الثمانية (§18.2 — Correlation ID) · Missing Audit Evidence خطر R-111709 · سلاسل الملاحظة السلفية (لا flip).

## البدائل (Options Considered)

1. **Wazuh فوراً** — مرفوض: الحرفية مشروطة ("عند الحاجة" — دراسة أولاً) — و§27 حرفياً ("تثبيت SIEM" محظور).
2. **بلا سجل أمني مركزي للأبد** — مرفوض: Missing Audit Evidence خطر High — وAudit Governance مجال معلن (§20.1).
3. **SIEM بلا متطلبات احتفاظ** — مرفوض: "يجب تحديد متطلبات الاحتفاظ بالسجلات، وسلامتها، وصلاحيات الوصول إليها وفق المتطلبات الحكومية" حرفياً.

## القرار (Decision) والمسوغة (Rationale)

نموذج **السجل-الأمني-المركزي-المؤجل**: الأحداث الحادية عشرية إطار ما يُسجل — والمتطلبات الثمانية حقول كل حدث (Timestamp · Actor · Correlation ID · Policy Decision) — وحرفية السجلات النظيفة قيد مطلق (لا كلمات مرور أو Tokens أو Secrets) — وSIEM بقرار معتمد عند الحاجة الفعلية والمتطلبات الحكومية — التفصيل: [D-111718](../security/security-logging-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: أدلة تدقيق كاملة قابلة للارتباط — بلا تسريب بالسجلات. سلبية: بلا منصة SIEM — التحليل اليدوي مؤقتاً.

## العواقب التشغيلية (Operational Consequences)

السجلات الحية كما هي — التكامل بقرار.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [D-111718](../security/security-logging-specification.md).
