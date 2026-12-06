# ADR-112024: اعتماد نموذج تصريح الاستعادة (Recovery Authorization Model)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112024 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.20 — ضمن 11.1 |

## السياق (Context)

"Recovery Authorization" والضوابط التسعة والتصريحات المعلنة — **"منع استعادة النسخ فوق قاعدة الإنتاج دون موافقة"** — **"Every Recovery Action must be authorized and auditable"** — والاتساق السلفي ("كل إجراء يجب أن يكون مصرحاً به" — D-111912 و"أي قبول للمخاطر يحتاج إلى جهة مخولة" — D-111807 — لا flip).

## بيان المشكلة (Problem Statement)

هل تُصرح إجراءات الاستعادة بنموذج موحد أم حسب الحدث؟

## محددات القرار (Decision Drivers)

الحرفيات (منع الاستعادة فوق الإنتاج · كل إجراء مصرح وقابل للتدقيق) · الضوابط التسعة · SoD السلفي.

## البدائل (Options Considered)

1. **استعادة حرجة بقرار تقني فقط** — مرفوض: "منع استعادة النسخ فوق قاعدة الإنتاج دون موافقة" حرفياً.
2. **استعادة غير موثقة** — مرفوض: "authorized and auditable" حرفياً و"حفظ أدلة الاستعادة".
3. **نموذج التصريح والأدلة موحد** — مقبول: الموافقات والأدلة إلزامية.

## القرار (Decision) والمسوغة (Rationale)

اعتماد نموذج التصريح (منع الاستعادة فوق الإنتاج دون موافقة · البيئة المستهدفة · نقطة الاستعادة الموثقة · أدلة الاستعادة) — وكل إجراء مصرح وقابل للتدقيق حرفياً — التفصيل: [../resilience/postgresql-recovery-specification.md](../resilience/postgresql-recovery-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: لا استعادة عشوائية — R-112011 مغطاة. سلبية: بلا استعادة فعلية — النموذج توثيقي.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا إجراءات تنفيذية.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../resilience/postgresql-recovery-specification.md](../resilience/postgresql-recovery-specification.md).
