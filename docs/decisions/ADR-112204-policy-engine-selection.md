# ADR-112204: تأجيل اختيار محرك السياسات (Policy Engine Selection)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112204 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.22 — ضمن 11.1 |

## السياق (Context)

المرشحون (OPA · Conftest · Sentinel · Checkov) والمقارنة ×6 — **"لا يعني إدراج هذه الأدوات اعتماد أي منها. الاختيار النهائي يحتاج إلى تقييم توافق الأدوات وتكلفتها وصيانتها"** — و**"تثبيت OPA أو Conftest" حرفياً خارج النطاق §29** — والجسد: صفر أدوات مثبتة.

## بيان المشكلة (Problem Statement)

هل يُعتمد محرك سياسات قبل الموارد؟

## محددات القرار (Decision Drivers)

الحرفية (الإدراج لا اعتماد · التوافق والتكلفة والصيانة) · خارج النطاق حرفياً · لا مزود معتمد (سلف — لا flip) · Gate 3.

## البدائل (Options Considered)

1. **تثبيت OPA فوراً** — مرفوض: "تثبيت OPA أو Conftest" حرفياً خارج النطاق §29.
2. **اعتماد أداة بلا تقييم توافق** — مرفوض: "الاختيار النهائي يحتاج إلى تقييم توافق الأدوات وتكلفتها وصيانتها" حرفياً.
3. **تأجيل الاختيار بالمرشحين الموثقين** — مقبول: Policy Engine: NOT SELECTED.

## القرار (Decision) والمسوغة (Rationale)

توثيق المرشحين والمقارنة — وتأجيل الاختيار بعد التقييم التوافقي (Gate 3) — التفصيل: [../governance/policy-engine-evaluation.md](../governance/policy-engine-evaluation.md).

## العواقب الأمنية (Security Consequences)

إيجابية: الأدوات مسندة بالتوافق الفعلي — لا تضخم. سلبية: بلا محرك — التقييم توثيقي.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا تثبيت — الفحص الآلي يثبت الصفر الأدواتي.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../governance/policy-engine-evaluation.md](../governance/policy-engine-evaluation.md).
