# ADR-112008: تأجيل جدولة النسخ الاحتياطي (Backup Frequency)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112008 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.20 — ضمن 11.1 |

## السياق (Context)

"Backup Frequency" ضمن الأساسيات التسعية — **"القيم النهائية تحتاج إلى BIA وتحليل التكلفة والقدرات التقنية"** — **"RTO and RPO must be business-driven, not arbitrarily selected"** — والجسد: صفر Jobs فعلية (RPO غير قابل للتحقق أصلاً).

## بيان المشكلة (Problem Statement)

هل تُحدد جدولة النسخ الآن أم تؤجل؟

## محددات القرار (Decision Drivers)

الحرفيات (القيم بعد BIA · business-driven) · الجسد (لا Jobs ولا نسخ) · خارج النطاق ("إنشاء Backup Jobs فعلية" — §31 حرفياً) · Gate 2/3.

## البدائل (Options Considered)

1. **جدولة يومية فورية** — مرفوض: "إنشاء Backup Jobs فعلية" حرفياً خارج النطاق.
2. **إهمال الجدولة** — مرفوض: RPO مستهدف يتطلب تردداً محدداً عند التنفيذ.
3. **تأجيل الجدولة بعد RPO المعتمد** — مقبول: التردد يشتق من RPO لا العكس.

## القرار (Decision) والمسوغة (Rationale)

توثيق إطار الجدولة (يشتق التردد من RPO المعتمد ونافذة النسخ) — وتأجيل أي Jobs بعد Gate 2 وGate 3 — التفصيل: [../resilience/backup-policy.md](../resilience/backup-policy.md).

## العواقب الأمنية (Security Consequences)

إيجابية: التردد مسند بأهداف بيانات لا اعتباط. سلبية: بلا نسخ — لا حماية فعلية.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا Jobs — الفحص الآلي يثبت الصفر.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../resilience/backup-policy.md](../resilience/backup-policy.md).
