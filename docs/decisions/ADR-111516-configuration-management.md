# ADR-111516: إدارة إعدادات النشر (Configuration Management)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111516 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §24 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## السياق (Context)

§18.1 الفصل الثلاثي (Build-Time · Runtime · Secret Configuration) والمتطلبات الثمانية (§18.2 — **"No Secrets in Git"** · **"No Production Values in Local Environment"**) والانحراف (§18.3) — **والجسد الحي**: القوالب الثلاث حيّة (environments ×3 — سلف CFG) وطبقات الإعدادات الخمس والانحراف الخماسي سلفان (CFG-001/013 — التقاطعات حرفية لا flip).

## بيان المشكلة (Problem)

أي إدارة إعدادات تُعتمد للنشر فوق السلف؟

## محددات القرار (Decision Drivers)

الفصل الثلاثي · الثماني (الأسرار والإنتاج) · الانحراف الخماسي · الجسد (القوالب الحية) · سلاسل CFG (لا flip — الربط لا الاستبدال).

## البدائل (Options)

1. **إعدادات مبنية داخل الصور** — مرفوض: الفصل الثلاثي صريح (Runtime منفصل) و"No Embedded Secrets" (§8.2).
2. **قيم Production محلياً** — مرفوض: "No Production Values in Local Environment" حرفياً + CFG-002 المطلق.
3. **بلا آلية انحراف** — مرفوض: Environment Drift (§27) خطر معلن — وCFG-013 سلفاً.

## القرار المقترح (Proposed Decision)

إدارة **الإعدادات-الثلاثية-المجسدة**: الفصل الثلاثي إطار النشر (Build-Time / Runtime / Secret) — والمتطلبات الثمانية قيود (التحقق والفشل سلفاً CFG-008) — والانحراف الخماسي مرتبط بالبيئات الثلاث الحية (السلف CFG-013 يمد لا يستبدل) — وحقن الأسرار الآمن بقرارات CFG-006 — والتوثيق سلفاً (CFG-014) — التفصيل: [D-111514](../engineering/development-environment/cicd/configuration-management-strategy.md).

## العواقب (Consequences)

إيجابية: سلسلة إعدادات متسقة عبر ثلاث مراحل — لا ازدواج. سلبية: بلا حقن إنتاج — بالقرارات عند أول نشر.

## المخاطر (Risks)

Environment Drift (§27) — "Configuration Validation" تعالج حرفياً.

## الأثر الأمني (Security Impact)

"No Secrets in Git" والفصل الثلاثي — قيود التصميم ذاتها.

## الأثر التشغيلي (Operational Impact)

القوالب الثلاث الحية كما هي — أي إعداد بقرار.

## الأثر على الاختبار (Testing Impact)

Testing Settings الحية نمط الفصل — لا قيم إنتاج.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111514](../engineering/development-environment/cicd/configuration-management-strategy.md).
