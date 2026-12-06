# ADR-11136: استراتيجية نسخ المحطة الاحتياطي (Workstation Backup Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11136 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 |

## السياق (Context)

§18 حرفياً: ما يستحق النسخ (خمسة) وما يستبعد/يحمى (خمسة) والحرفية الفاصلة **"النسخ الاحتياطي للكود لا يغني عن النسخ الاحتياطي لقواعد البيانات أو خدمات التخزين"** — وBackups Encrypted Backup Strategy (§15) — والقائم: Git remote (REP-010) كنسخ الكود التصميمي.

## بيان المشكلة (Problem)

أي سياسة نسخ للمحطة دون تنفيذ وجهات أو أدوات الآن؟

## محددات القرار (Decision Drivers)

الخمسة والخمسة حرفياً · التشفير الإلزامي (§15) · لا حسابات سحابية (D-43/D-44) · Reproducibility (§2) — الاستعادة كلها بأوامر موثقة.

## البدائل (Alternatives)

1. **خدمة نسخ سحابية الآن** — مرفوض: حسابات سحابية محظورة + مزامنة الممنوعة (WSA-014).
2. **نسخ node_modules/.venv** — مرفوض: Rebuildable — مستبعدة حرفياً.
3. **الاكتفاء بنسخ الكود للقواعد أيضاً** — مرفوض: الحرفية الفاصلة صريحة.

## القرار المقترح (Proposed Decision)

سياسة الالتقاط (خمسة) والاستبعاد (خمسة) كما حرفياً §18 — Git remote أساس الكود (REP-010) — أي نسخ إضافي (Local Dev Data · Configs) مشفر ومستقبلي بقرار — ونسخ القاعدة/التخزين مسؤوليات منفصلة بقراراتها (FR-DB-008) — التفصيل: [WSA-016](../engineering/development-environment/workstation/backup-recovery-strategy.md).

## العواقب (Consequences)

إيجابية: حدود نسخ واضحة بلا حمل زائد. سلبية: بلا وجهة فعلية الآن — بقرارها المستقبلي.

## المخاطر (Risks)

فقدان بيانات تطوير محلية مهمة — Important Development Data ضمن الالتقاط عند تحديده.

## الأثر الأمني (Security Impact)

**لا تُنسخ الأسرار لأي جهة** والنسخ مشفر — حرفياً §15/§18.

## الأثر التشغيلي (Operational Impact)

الاستعادة الكاملة = clone + install + .env من قالب — موثقة بخطوات DEA-010.

## الأثر على الاختبار (Testing Impact)

اختبار الاستعادة الدوري مستقبلي بقرار (Backup & Restore Testing — FR-DB-008).

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [WSA-016](../engineering/development-environment/workstation/backup-recovery-strategy.md).
