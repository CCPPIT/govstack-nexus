# ADR-111613: إدارة State للبنية ككود (IaC State Management)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111613 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §28) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.16 — ضمن 11.1 |

## السياق (Context)

§14.6 المحددات السبعة (Storage Location · Access Control · Encryption · Locking · Backup · Recovery · Audit) والحرفية الحاكمة: **"لا يجوز حفظ State Files حساسة داخل Git Repository بصورة غير محمية"** — **والجسد**: صفر State Files فعلي (صفر *.tfstate — فحص آلي) — وسيناريو التهديد (§16.3: Leaked State File → Sensitive Data Exposure → Secure State Storage).

## بيان المشكلة (Problem)

كيف تُدار State Files بلا تسريب؟

## محددات القرار (Decision Drivers)

الحرفية (لا Git غير محمي) · السبعة (Locking · Encryption · Audit) · State File Exposure خطر §26 · القاعدة الأسرارية المطلقة السلفية (لا flip).

## البدائل (Options)

1. **State Files بالGit** — مرفوض: الحرفية صريحة ("لا يجوز حفظ State Files حساسة داخل Git Repository بصورة غير محمية") وState File Exposure خطر معلن.
2. **State محلية غير مشفرة** — مرفوض: Encryption وAccess Control مطلبان — والفاقد غير قابل للاستعادة.
3. **بلا State أصلاً** — مرفوض: الأدوات التصريحية تحتاج State (Terraform/OpenTofu — §14.6) — إدارة إلزامية عند التبنّي.

## القرار المقترح (Proposed Decision)

سياسة **State-البعيد-المشفى**: التخزين البعيد المشفر بالقرار (بعد اختيار الأداة — Remote Backend) — والمحددات السبعة قيود الإدارة (State Locking للتوازي · Access Control بالأدوار · Backup وRecovery · Change Audit) — والحرفية قيد مطلق — والتفصيل: [D-111611](../engineering/infrastructure/iac-state-management-policy.md).

## العواقب (Consequences)

إيجابية: لا تسريب حساسيات — State محمية وقابلة للاستعادة. سلبية: بلا State فعلي — السياسة للتبني المستقبلي.

## المخاطر (Risks)

State File Exposure (§26) — "Secure State Management" تعالج حرفياً.

## الأثر الأمني (Security Impact)

جوهر القرار — Encryption وAccess Control وAudit.

## الأثر التشغيلي (Operational Impact)

صفر State — أي State بقرار التبنّي.

## الأثر على الاختبار (Testing Impact)

Drift Detection بالState — اتساق سلاسل CFG-013.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §28). — التفصيل: [D-111611](../engineering/infrastructure/iac-state-management-policy.md).
