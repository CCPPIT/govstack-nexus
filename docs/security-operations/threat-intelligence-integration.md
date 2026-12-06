# تكامل الاستخبارات التهديدية — Threat Intelligence Integration Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | الاستخبارات التهديدية (D-111909 — §11) |
| **معرف الوثيقة** | MVB-PH11.1.19-D-111909 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## الغرض

توثيق معلومات فهم التهديدات ومؤشراتها وأساليبها وتكاملها — بجرد فعلي.

## النطاق

المصادر السبعة · الفئات الستة · المتطلبات الستة.

## التفاصيل التقنية

### 1) المصادر (§11.1 — السبعة)

CISA Advisories · CERT Advisories · National CERT Feeds · MITRE ATT&CK · Trusted Vulnerability Feeds · Vendor Security Advisories · Approved Threat Intelligence Providers — **والجسد الحي**: مصادر حكومية (CISA/CERT) قراءة تقييمية بلا تكامل فعلي (فحص آلي — §30 "إنشاء تكاملات Threat Intelligence فعلية" محظور حرفياً) — والاتساق السلفي (MITRE ATLAS لأمن AI — D-111821 وMITRE ATT&CK هنا — لا flip).

### 2) الفئات (§11.2 — الستة) والمتطلبات (§11.3 — الستة) والحرفية

IoCs · TTPs · Vulnerability Intelligence · Threat Actor Context · Malware Intelligence · Infrastructure Indicators — والمتطلبات: التحقق من موثوقية المصدر · تسجيل وقت الحصول · تحديد صلاحية المؤشرات · تقليل الإيجابيات الكاذبة · **"عدم حظر موارد تلقائياً دون سياسة معتمدة"** · حماية مصادر المعلومات من التلاعب — والمعيارية (STIX/TAXII "عند الحاجة إلى تبادل Threat Intelligence بصورة معيارية") — والجسد: صفر تكاملات ومخزون IoC فارغ منشأً (لا ادعاء — §30).

## الاعتماديات

[siem-evaluation.md](siem-evaluation.md) — D-111906 · [security-alert-management.md](security-alert-management.md) — D-111910 · قرار ADR-111910.

## معايير القبول

AC-10 (توثيق Threat Intelligence Integration) — السبعة والستة والستة بالحرفية.

## المراجع

- [../security-testing/ai-security-test-specification.md](../security-testing/ai-security-test-specification.md) — MITRE ATLAS سلفاً · [detection-rules-catalog.md](detection-rules-catalog.md) — D-111908 · قرار ADR-111910.
