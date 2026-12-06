# ADR-112020: اعتماد خطة التعافي من الفدية (Ransomware Recovery)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112020 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.20 — ضمن 11.1 |

## السياق (Context)

المتطلبات العشرية وتدفق التعافي الثمانية — **"يجب التنسيق بين خطة التعافي وخطة Incident Response الواردة في Phase 11.1.19"** — والاتساق السلفي المعلن (الدورة السبعية والاحتواء المصرح — D-111912 — لا flip) وR-112005 (Ransomware Backup Destruction — Critical).

## بيان المشكلة (Problem Statement)

هل يُعتمد مسار تعافٍ مخصص للفدية؟

## محددات القرار (Decision Drivers)

الحرفية (التنسيق المعلن) · المتطلبات العشرية (Immutable · Isolated · Separate Credentials) · DR-007 (D-112008) · R-112005 · Gate 3/8.

## البدائل (Options Considered)

1. **الاكتفاء بالخطة العامة** — مرفوض: R-112005 Critical والفدية تهدم النسخ العادية حرفياً.
2. **دفع الفدية** — مرفوض: خارج أي إطار مهني وحوكمة معلنة.
3. **اعتماد المسار المخصص بالتنسيق** — مقبول: متسق مع الاستجابة السلفية والنسخ المحمية.

## القرار (Decision) والمسوغة (Rationale)

اعتماد خطة التعافي من الفدية (المتطلبات العشرية والتدفق الثمانية) — بالتنسيق المعلن مع خطة Incident Response السلفية (D-111912) — والبنية المحمية بعد Gate 3 — التفصيل: [../resilience/ransomware-recovery-plan.md](../resilience/ransomware-recovery-plan.md).

## العواقب الأمنية (Security Consequences)

إيجابية: R-112005 مغطاة بمسار مخصص وتنسيق معلن. سلبية: بلا بنية محمية فعلية — الخطة توثيقية.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا بنية جديدة — الفحص الآلي يثبت الصفر.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../resilience/ransomware-recovery-plan.md](../resilience/ransomware-recovery-plan.md).
