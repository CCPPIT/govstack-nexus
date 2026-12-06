# سجل قرارات هندسة الاختبارات الأمنية — Security Testing ADR Register

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل قرارات 11.1.18 (D-111826 — §32) |
| **معرف الوثيقة** | MVB-PH11.1.18-D-111826 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## الغرض

توثيق سجل قرارات الأرشفة والتبني داخل المرحلة — والحرفية الحاكمة: **"يجب أن تكون الاختبارات محكومة بالنطاق والتصريح، خصوصاً عند التعامل مع أنظمة حكومية أو خارجية"** — بجرد فعلي.

## النطاق

القرارات الثلاثية · الجسد.

## التفاصيل التقنية

### 1) القرارات (ADR-111801..111803 — الثلاثية)

| ADR | Decision | Status |
|---|---|---|
| ADR-111801 | Adopt Systematic Threat Modeling Methodology (الدورة التسعية — D-111802/111805/111806/111807) | Proposed — Pending Approval |
| ADR-111802 | Adopt STRIDE Classification as Threat Analysis Baseline (الستة — D-111803) | Proposed — Pending Approval |
| ADR-111803 | Maintain Attack Surface Inventory as Living Document (الحادية عشرية — D-111804) | Proposed — Pending Approval |

### 2) الجسد والحرفية

**"هذا الهيكل مقترح للتوثيق والتنظيم، ولا يعني إنشاء الملفات أو تشغيل الأدوات"** — متسقة حرفياً مع الأرشيف السلفي (نمطaً — سجل السلف ADR-111721 — لا flip) — **والجسد الفعلي الدقيق**: 24 قراراً بمجلد decisions (النقطة الفارقة الثامنة — فصل النمطين الثلاثة سلفياً) — والسجل فارغ منشأً — وصفر أدوات مثبتة (§36 — فحص آلي) — والقرارات الثلاثية المحورية (النمذجة المنهجية · STRIDE · سجل سطح الهجوم) والتسعة التكاملية (أدوات واستراتيجيات وحوكمة ومقاييس — النمطان السلفيان).

## الاعتماديات

[../security/adr-register.md](../security/adr-register.md) — سجل 11.1.17 السلفي (ADR-111701..111722) · [../engineering/development-environment/testing/security-testing-strategy.md](../engineering/development-environment/testing/security-testing-strategy.md) — D-111209 · قرار ADR-111801..111803.

## معايير القبول

AC-25 (توثيق Security ADR Register) — الثلاثية بالحرفية والجسد الفعلي ×24.

## المراجع

- [../../docs/decisions/](../../docs/decisions/) — السجل الفعلي · [threat-risk-register.md](threat-risk-register.md) — D-111807 · قرارات ADR-111801..111803.
