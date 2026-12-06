# ADR-11135: موقع تخزين المشروع (Project Storage Location)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11135 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 |

## السياق (Context)

§16 حرفياً: معايير الموقع الستة والمخطط المقترح **`Development/ └── govstack-nexus/`** والممنوعات الأربع — و**§23: Creating Project Directories محظور** — وnode_modules عميق بحدود مسارات Windows.

## بيان المشكلة (Problem)

أين يُستنسخ المستودع وكيف يضمن الموقع الأداء والنسخ والصلاحيات؟

## محددات القرار (Decision Drivers)

الممنوعات الأربع حرفياً (مسارات طويلة · مزامنة Cloud Sync لقواعد مؤقتة · أسرار بالمستودع · مسارات صلاحيات/أداء) · SSD حرفياً · Backup Compatibility (WSA-016).

## البدائل (Alternatives)

1. **إنشاء Development/ الآن** — مرفوض: §23 حرفياً.
2. **مسار سطح المكتب/مستندات** — مرفوض: تداخل مزامنة (OneDrive) ومسارات ثقيلة — الممنوعان 2 و4.
3. **مسار عميق متعدد المستويات** — مرفوض: الممنوع الأول (MAX_PATH وnode_modules).

## القرار المقترح (Proposed Decision)

المخطط الحرفي `Development/govstack-nexus/` **التصميم الموصى به** — على SSD وقرص مشفر (WSA-013) وبلا مزامنة حية — والاستنساخ الفعلي بقرار وموافقة مستقلة (أمر clone الموثق) — التفصيل: [WSA-014](../engineering/development-environment/workstation/filesystem-storage-strategy.md).

## العواقب (Consequences)

إيجابية: موقع قصير ثابت يستوفي المعايير الستة. سلبية: بلا موقع فعلي الآن — التصميم حصراً.

## المخاطر (Risks)

اختيار موقع متعارض عند التطبيق — الممنوعات الأربع واجبة-المنع عند الاستنساخ.

## الأثر الأمني (Security Impact)

قرص مشفر (Device Encryption) + بلا أسرار بالمسار — ضمن خط الأساس.

## الأثر التشغيلي (Operational Impact)

أداء hot-reload وGit يتحسن بمسار قصير على SSD.

## الأثر على الاختبار (Testing Impact)

لا أثر — الاختبارات مستقلة عن الموقع.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [WSA-014](../engineering/development-environment/workstation/filesystem-storage-strategy.md).
