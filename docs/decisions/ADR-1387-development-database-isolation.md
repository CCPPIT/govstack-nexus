# ADR-1387: عزل قاعدة التطوير (Development Database Isolation)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1387 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Proposed** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## السياق (Context)

§7 البيئات الأربع و**"لا يجوز استخدام Production Database للاختبارات المحلية"** ومتطلبات العزل السبعة — **والقائم منفذ فعلاً**: govstack_nexus للتطوير (compose — حجم دائم nexus_pgdata) ≠ :memory: للاختبار (منفصلة حصراً — "تُنشأ وتُحذف مع كل جلسة") + قوالب بيئات ثلاثة (development/staging/production) + production إلزامي البيئة بلا قاعدة.

## بيان المشكلة (Problem)

أي نموذج عزل للتطوير يُعتمد رسمياً وكيف يمنع تلوث البيانات؟

## محددات القرار (Decision Drivers)

متطلبات العزل السبعة حرفياً · Production Data in Development (**Critical**) · الجسد القائم المنفذ · §25 (لا قواعد جديدة).

## البدائل (Alternatives)

1. **قاعدة اختبار PostgreSQL مشتركة بالتطوير** — مرفوض جزئياً: :memory: أقوى عزلاً وأسرع — وتعميم PostgreSQL للاختبار بقرار مستقبلي عند حاجة توافق Schema.
2. **مشاركة قاعدة تطوير بين المطورين** — مرفوض: يكسر العزل والبيانات الاصطناعية.
3. **بيئة اختبار على الإنتاج** — مرفوض: الحرفية صريحة بالمنع.

## القرار المقترح (Proposed Decision)

اعتماد النموذج القائم رسمياً: **قاعدة تطوير محلية لكل مطور** (compose — بيئة مستقلة لكل clone) + **قاعدة اختبار :memory: منفصلة حصراً** + بيئات Staging/Production معلنة بلا instances حتى قرارات نشرها — المتطلبات السبعة معياراً — التفصيل: [DBE-005](../engineering/development-environment/database/environment-isolation-specification.md).

## العواقب (Consequences)

إيجابية: عزل حاسم منفذ — Critical مغطاة. سلبية: عدم تطابق محرك الاختبار مع الإنتاج (SQLite vs PostgreSQL) — موثق بقرار ADR-1388.

## المخاطر (Risks)

Production Data in Development (**Critical**) — النموذج المنفصل يعالج.

## الأثر الأمني (Security Impact)

بيانات التطوير اصطناعية محلية — لا تسرب صعوداً.

## الأثر التشغيلي (Operational Impact)

docker-up لكل مطور — لا اعتماد شبكة مشتركة.

## الأثر على الاختبار (Testing Impact)

22 اختباراً معزولة تماماً — لا تلوث (High معالج).

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [DBE-005](../engineering/development-environment/database/environment-isolation-specification.md).
