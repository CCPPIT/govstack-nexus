# ADR-11218: استراتيجية سجل الحزم (Package Registry Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11218 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) — **حالة §22 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## السياق (Context)

§17 التقييم السباعي (Public · Private · Organization · Publishing · Access Control · Authentication · Provenance) ومتطلبات الأمن الستة ("عدم تخزين Registry Tokens في Git") والحرفية: **"لا يُعتمد Private Registry إلا إذا ظهرت حاجة فعلية"** — والجسد: السجل العام الافتراضي فقط (.npmrc بلا registry= — فحص آلي) وحزم @nexus/* workspace محلية (لا نشر) — و§26: إنشاء Private Registry محظور.

## بيان المشكلة (Problem)

أي استراتيجية سجل تُعتمد ومتى يُبنى الخاص؟

## محددات القرار (Decision Drivers)

الحرفية (حاجة فعلية أولاً) · الستة الأمنية · Dependency Confusion (High) · الجسد (بلا حاجة الآن) · §26.

## البدائل (Options)

1. **Private Registry الآن (احترازياً)** — مرفوض: الحرفية صريحة — بلا حاجة فعلية + §26.
2. **نشر @nexus/* خارجياً** — مرفوض: بلا Versioning Strategy خارجي (§16.1 قاعدة 7) — وبلا حاجة.
3. **بلا سياسة تسمية** — مرفوض: انتحال الأسماء (Confusion) — @nexus/* المعتمدة تحمي.

## القرار المقترح (Proposed Decision)

استراتيجية **العام-المقفل**: السجل العام الافتراضي (بلا تجاوزات — .npmrc نظيفة) + الحزم الداخلية workspace محلية (@nexus/*) — وPrivate Registry يُعتمد بقرار معتمد عند أول حاجة موثقة فقط — ومتطلبات الأمن الستة شروطه (لا Tokens بGit · فصل الصلاحيات · Provenance) — التفصيل: [DEP-014](../engineering/development-environment/dependencies/internal-package-governance.md).

## العواقب (Consequences)

إيجابية: صفر بنية تحتية زائدة — Confusion محدودة بالنطاق. سلبية: بلا cache مركزي مؤسسي — بقراره عند الحاجة.

## المخاطر (Risks)

Dependency Confusion (High — §25) — Registry Governance و@nexus يعالجان.

## الأثر الأمني (Security Impact)

لا Tokens بالمستودع (فحص آلي مستمر) — Provenance شرط مستقبلي.

## الأثر التشغيلي (Operational Impact)

التثبيت من العام القائم — بلا انقطاع.

## الأثر على الاختبار (Testing Impact)

CI يثبت من القفل والعام — كما هو.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §27). — التفصيل: [DEP-014](../engineering/development-environment/dependencies/internal-package-governance.md).
