# حوكمة الحزم الداخلية — Internal Package Governance

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | الحزم الداخلية والسجل الخاص (DEP-014 — الخرج DEP-D14 · §16 و§17) |
| **معرف الوثيقة** | MVB-PH11.1.10-DEP-014 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## الغرض

توثيق حوكمة الحزم الداخلية (§16) واستراتيجية السجل الخاص (§17) — بالحرفيتين: **"يجب أن يكون اتجاه الاعتماد واضحاً، وأن تتجنب الحزم المشتركة الاعتماد على تطبيقات أعلى منها في البنية"** و**"لا يُعتمد Private Registry إلا إذا ظهرت حاجة فعلية"** — بجرد فعلي للرسم المنفذ.

## النطاق

القواعد الثمانية · الرسم · استراتيجية السجل · متطلبات الأمن.

## التفاصيل التقنية

### 1) القواعد الثمانية (§16.1) مقابل الجسد

| القاعدة | الحالة |
|---|---|
| عدم تكرار الشيفرة المشتركة دون مبرر | منفذ — 9 حزم @nexus بمسؤوليات منفصلة |
| تعريف مسؤولية واضحة لكل Package | منفذ — أسماء الحزم موثقة بسلاسل المرحلة 10 |
| تجنب Circular Dependencies | منفذ — الرسم الفعلي بلا حلقات (فاحص module-graph السلفي) |
| تحديد Public API للحزم | منفذ — @nexus/* بجذر exports موثق |
| توثيق Dependencies | منفذ — package.json لكل حزمة موثق |
| منع الاعتماد على تفاصيل داخلية غير مستقرة | منفذ — الربط بworkspace: لا أعماق |
| تحديد Versioning عند النشر الخارجي | مستقبلي — لا نشر (بقرار) |
| فحص Dependency Graph | منفذ — رسم §16.2 المفحوص آلياً |

### 2) الرسم الفعلي (§16.2 — بالجسد)

apps/web → @nexus/ui → @nexus/design-system + @nexus/utilities → @nexus/shared-types · و@nexus/api-contracts و@nexus/shared-types **بصفر اعتماديات** (فحص آلي — أوراق الرسم) — والحرفية منفذة حرفياً: الاعتماد نازل (apps فوق packages) والحزم المشتركة لا تعتمد تطبيقاً — و@nexus/eslint-config وtypescript-config أدوات (أوفرها packages/* بالقفل).

### 3) استراتيجية السجل الخاص (§17 — بالحرفية)

التقييم المستقبلي: Public Registry · Private Registry · Organization Package Registry · Internal Package Publishing · Package Access Control · Registry Authentication · Package Provenance — والحرفية الحاكمة: **"لا يُعتمد Private Registry إلا إذا ظهرت حاجة فعلية"** — والجسد الحالي: السجل العام الافتراضي فقط (.npmrc بلا registry= — فحص آلي) والحزم workspace محلية (لا نشر) — والاعتماد بقرار ADR-11218 عند أول حاجة موثقة.

### 4) متطلبات أمن السجل (§17 — الستة)

عدم تخزين Registry Tokens في Git (قاعدة الأسرار CFG-006 الموازية) · تقييد صلاحيات النشر · فصل القراءة عن النشر · مراجعة الحزم المنشورة · منع انتحال أسماء الحزم الداخلية (@nexus/* scoped يحمي) · توثيق سياسة التسمية (@nexus/* المعتمدة سلفاً) — والخطر المقابل: Dependency Confusion (High — §25) — Registry Governance يعالج (النطاق @nexus + بلا سجل خاص الآن).

## الاعتماديات

[javascript-dependency-strategy.md](javascript-dependency-strategy.md) — DEP-002 · [dependency-approval-checklist.md](dependency-approval-checklist.md) — DEP-007 · [../configuration/configuration-architecture.md](../configuration/configuration-architecture.md) — الأسرار · قرار ADR-11218/11223.

## معايير القبول

AC-12 (توثيق Internal Package Governance) — الثمانية والرسم والسجل بالحرفيتين · AC-15 (سياسة السجل).

## المراجع

- [../../../../pnpm-workspace.yaml](../../../../pnpm-workspace.yaml) — المساحات · [../architecture/repository/repository-structure.md](../../../architecture/repository/repository-decisions.md) — REP-001 · [dependency-readiness-report.md](dependency-readiness-report.md) — Dependency Confusion (High).
