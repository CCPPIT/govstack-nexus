# ADR-112022: تأجيل اختيار تقنيات الاستعادة (Recovery Technology Selection)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112022 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.20 — ضمن 11.1 |

## السياق (Context)

القدرات الثمانية والمرشحون (PostgreSQL Native Tools · pgBackRest/Barman · S3-Compatible · Immutable Storage · Terraform/OpenTofu · Versioned Images · Prometheus/Grafana · OpenSearch) — **"يجب تقييم كل تقنية وفق توافقها مع البيئة الفعلية قبل اعتمادها"** — والجسد: صفر أدوات مثبتة (فحص آلي).

## بيان المشكلة (Problem Statement)

هل تُعتمد تقنيات الاستعادة الآن أم تؤجل للتقييم؟

## محددات القرار (Decision Drivers)

الحرفية (التوافق مع البيئة الفعلية) · خارج النطاق ("نشر PostgreSQL Backup Tools" — §31 حرفياً) · لا Cloud معتمد · Gate 3.

## البدائل (Options Considered)

1. **نشر pgBackRest فوراً** — مرفوض: "نشر PostgreSQL Backup Tools" حرفياً خارج النطاق.
2. **اعتماد قائمة كاملة دفعة واحدة** — مرفوض: نمط الحد الأدنى السلفي ("لا ينبغي اعتماد جميع هذه الأدوات دفعة واحدة" — D-111902) ولا flip.
3. **تأجيل الاختيار بالتقييم التوافقي** — مقبول: المرشحون موثقون والاختيار بعد البيئة.

## القرار (Decision) والمسوغة (Rationale)

توثيق القدرات الثمانية والمرشحين — وتأجيل أي اعتماد بعد التقييم التوافقي مع البيئة الفعلية (Gate 3) — التفصيل: [../resilience/backup-architecture.md](../resilience/backup-architecture.md).

## العواقب الأمنية (Security Consequences)

إيجابية: الأدوات مسندة بالتوافق الفعلي — لا تضخم. سلبية: بلا أدوات — التنفيذ مؤجل.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا تثبيت — الفحص الآلي يثبت الصفر الأدواتي.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../resilience/backup-architecture.md](../resilience/backup-architecture.md).
