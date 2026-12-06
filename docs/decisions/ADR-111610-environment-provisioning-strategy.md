# ADR-111610: استراتيجية تجهيز البيئات (Environment Provisioning Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111610 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §28) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.16 — ضمن 11.1 |

## السياق (Context)

§13.1 المراحل التسع (مثال Staging) ونموذج التجهيز (§13.2 — Definition → Plan → Policy Validation → Approval Gate → Provisioning → Configuration → Health Checks → Ready) والمتطلبات العشرية (§13.3 — Repeatable Provisioning · Version-Controlled Definitions · Teardown Governance) — **والجسد الحي**: البيئات الثلاثية موجودة فعلاً (environments ×3 — سلف CFG — قوالب آمنة) وصفر تجهيز فعلي (لا بيئات منشورة — §27).

## بيان المشكلة (Problem)

أي استراتيجية تجهيز تُعتمد؟

## محددات القرار (Decision Drivers)

النموذج الثماني (Approval Gate · Policy Validation) · المتطلبات العشرية (Repeatable · Version-Controlled · Teardown) · الجسد (القوالب الحية) · سلاسل CFG وADR-111519 (لا flip).

## البدائل (Options)

1. **تجهيز يدوي متكرر** — مرفوض: Repeatable Provisioning وVersion-Controlled Definitions مطلبان — واليدوي يناقض IaC.
2. **تجهيز فوري للبيئات** — مرفوض: §27 ("إنشاء Production Environment" و"إجراء تغييرات على البنية" محظوران).
3. **بلا استراتيجية** — مرفوض: INF-007 هدف معلن — والبيئات الثلاث القائمة تحتاج مساراً.

## القرار المقترح (Proposed Decision)

استراتيجية **التجهيز-النسخي-المأذون**: النموذج الثماني مسار كل بيئة (Policy Validation وApproval Gate إلزاميان — اتساق Approval Before Apply سلفاً) — والمتطلبات العشرية قيود التجهيز (Repeatable · Version-Controlled · Resource Tagging · Teardown Governance) — والبيئات الثلاث القائمة أهداف التجهيز بالترتيب (Development ثم Testing ثم Staging ثم Production Architecture — Stage 4 — §29) — والتفصيل: [D-111608](../engineering/infrastructure/environment-provisioning.md).

## العواقب (Consequences)

إيجابية: تجهيز قابل للتكرار والمراجعة — لا بيئات عشوائية. سلبية: بلا تجهيز فعلي — التفعيل بالمراحل والموافقات.

## المخاطر (Risks)

Uncontrolled Infrastructure Changes (§26) — "Change Approval" تعالج حرفياً.

## الأثر الأمني (Security Impact)

Access Governance وPolicy Validation — قيود التجهيز.

## الأثر التشغيلي (Operational Impact)

القوالب الثلاث الحية كما هي — أي تجهيز بقرار.

## الأثر على الاختبار (Testing Impact)

Testing Environment هدف التجهيز الثاني — :memory: الحي مستمر.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §28). — التفصيل: [D-111608](../engineering/infrastructure/environment-provisioning.md).
