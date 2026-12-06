# سجل مخاطر التهديدات — Threat Risk Register

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل المخاطر (D-111807 — §10) |
| **معرف الوثيقة** | MVB-PH11.1.18-D-111807 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## الغرض

توثيق تقييم التهديدات بمنهجية واضحة (§10) — الأبعاد والمصفوفة والمعالجة — والحرفيتان الحاكمتان — بجرد فعلي.

## النطاق

الأبعاد السبعة · المصفوفة · المعالجة الرباعية.

## التفاصيل التقنية

### 1) الأبعاد (§10.1 — السبعة)

Likelihood · Impact · Exploitability · Exposure · Asset Criticality · Existing Controls · Residual Risk.

### 2) المصفوفة (§10.2) والحرفية

المصفوفة الخماسية (Rare → Almost Certain) × الرباعية (Low → Critical Impact) — من Low/Low إلى Critical/Critical — **والحرفية الحاكمة: "هذه مصفوفة تخطيطية أولية، ويجب اعتماد تعريفات الاحتمالية والتأثير وحدود التصعيد رسمياً"** — متسقة حرفياً مع الستّي المنعّة السلفية ("لا توضع أهداف رقمية نهائية قبل وجود Baseline وقياس فعلي" — §29 — والتسلسل السادس للمنعّة — لا flip).

### 3) المعالجة (§10.3 — الرباعية) والحرفية الحرجة

Mitigate · Avoid · Transfer · Accept — **والحرفية الحاكمة: "لا يجوز قبول مخاطر Critical دون موافقة الجهة المخولة وتوثيق المبررات والضوابط التعويضية"** — متسقة حرفياً مع "أي قبول للمخاطر يحتاج إلى جهة مخولة ومبررات موثقة" (§27.3 — D-111823) وSecurity Exception Management السلفي (§20.1 — D-111720 — لا flip) — والجسد: صفر تقييمات رقمية منفذة (Baseline أولاً — الأدوات غير مثبتة — §36) — والسجل إطار التقييم (Risk Assessment بالدورة — D-111802).

## الاعتماديات

[system-threat-model.md](system-threat-model.md) — D-111802 · [../security/risk-register.md](../security/risk-register.md) — R-111701..111710 السلفي · قرار ADR-111804.

## معايير القبول

AC-08 (اعتماد Risk Assessment Methodology) — السبعة والمصفوفة والرباعية بالحرفيتين.

## المراجع

- [vulnerability-findings-register.md](vulnerability-findings-register.md) — D-111823 · [security-validation-metrics.md](security-validation-metrics.md) — D-111824 · قرار ADR-111804.
