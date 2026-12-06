# ADR-111514: استراتيجية التراجع والاستعادة (Rollback and Recovery Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111514 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §24 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## السياق (Context)

§16.1 التعريف والمحفزات السبعة (§16.2) والاستراتيجية (§16.3) — **والحرفية الحاكمة: "لا يمكن افتراض أن التراجع عن التطبيق سيعيد قاعدة البيانات تلقائياً إلى حالتها السابقة"** و**"يجب تصميم Recovery Strategy مستقلة للبيانات"** — وRTO/RPO: **"ولا ينبغي تحديد قيم رقمية نهائية قبل دراسة متطلبات Availability وData Criticality والقيود التشغيلية"** — والجسد: صفر Rollback فعلي (§28) وسلاسل Backup/Restore السلفية (DBE).

## بيان المشكلة (Problem)

أي استراتيجية تراجع تُعتمد بلا خداع بيانات؟

## محددات القرار (Decision Drivers)

الحرفيتان (الفصل عن قاعدة البيانات · Recovery مستقل) · المحفزات السبعة · RTO/RPO (بلا أرقام قبل الدراسة) · القاعدة الخامسة (§11.3 — التراجع محدد قبل النشر) · سلاسل DBE.

## البدائل (Options)

1. **Rollback شامل تلقائي** — مرفوض: الحرفية صريحة ("لا يمكن افتراض أن التراجع... سيعيد قاعدة البيانات") — و§13.3.
2. **RTO/RPO أرقام فورية** — مرفوض: الحرفية صريحة ("لا ينبغي تحديد قيم رقمية نهائية قبل دراسة") — والرباعية المنعّة سلفاً.
3. **بلا خطة** — مرفوض: CD-008 هدف معلن — وجاهزية Rollback شرط ثابت (§12.3/§15.2).

## القرار المقترح (Proposed Decision)

استراتيجية **التراجع-الطبقي-المنفصل**: التمييز الخماسي (Application · Image · Configuration · Database Recovery · Data Restoration) — لكل نوع مسار مستقل — والمحفزات السبعة معيار التفعيل (Healthy/Unhealthy — Continue/Stop Rollout) — وRecovery Strategy مستقلة للبيانات (سلاسل Backup/Restore السلفية أساسها) — وRTO/RPO يحددان بدراسة Availability وData Criticality (الحرفية — بلا أرقام الآن) — وجاهزية التراجع قبل النشر (القاعدة 5) — التفصيل: [D-111512](../engineering/development-environment/cicd/rollback-recovery-plan.md).

## العواقب (Consequences)

إيجابية: تراجع لا يفسد البيانات — Recovery مستقل وموثق. سلبية: بلا قيم RTO/RPO — الدراسة قبل القيم.

## المخاطر (Risks)

Incomplete Rollback (§27) — "Recovery Testing" تعالج حرفياً.

## الأثر الأمني (Security Impact)

Critical Security Regression محفز تراجع — والData Restoration بلا تسريب.

## الأثر التشغيلي (Operational Impact)

Backup/Restore السلفية أساس Recovery — أي توسع بقرار.

## الأثر على الاختبار (Testing Impact)

Verify Stable State خطوة إلزامية — والتراجع يختبر قبل الإنتاج.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111512](../engineering/development-environment/cicd/rollback-recovery-plan.md).
