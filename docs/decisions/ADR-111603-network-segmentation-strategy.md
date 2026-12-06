# ADR-111603: استراتيجية تقسيم الشبكات (Network Segmentation Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111603 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §28) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.16 — ضمن 11.1 |

## السياق (Context)

§7.2 التقسيم المنطقي (Edge → Gateway → Frontend Subnet + Backend Subnet → Data Subnet) و§7.3 المكونات العشرية و§7.4 المتطلبات — **والحرفية الحاكمة: "لا تعرض PostgreSQL مباشرة للإنترنت"** — **والجسد الحي**: شبكة compose الافتراضية (dev — بلا VPC فعلي — §27 حرفياً: "إنشاء VPC أو VNet" و"إنشاء Subnets أو Firewall Rules" خارج النطاق) وports محدودة بlocalhost.

## بيان المشكلة (Problem)

أي استراتيجية تقسيم تُعتمد بلا تعريض قاعدة البيانات؟

## محددات القرار (Decision Drivers)

الحرفية (لا PostgreSQL للإنترنت) · الأهداف السبعة (Database Isolation · Segmentation) · جدول المسارات (§7.5) · الجسد (شبكة داخلية حية) · §27.

## البدائل (Options)

1. **كل شيء على شبكة عامة** — مرفوض: الحرفية صريحة ("لا تعرض PostgreSQL مباشرة للإنترنت") وPublic Network Exposure خطر §26.
2. **VPC فعلي الآن** — مرفوض: §27 (إنشاء VPC محظور) — والبنية بلا Cloud أصلاً.
3. **بلا تصميم شبكة** — مرفوض: INF-003 هدف معلن — والنشر المستقبلي يحتاجه.

## القرار المقترح (Proposed Decision)

استراتيجية **التقسيم-الثلاثي-المصمم**: ثلاثة Segments (Frontend · Backend · Data) بإطار §7.2 — وقواعد §7.4 السبعة قيود التصميم (PostgreSQL وRedis داخليان — TLS للاتصالات المناسبة) — وجدول المسارات السبعة عشرية توثيق الاتصالات — والمنافذ بقرار Runtime الفعلي (حرفياً) — والتفصيل: [D-111603](../engineering/infrastructure/network-architecture.md).

## العواقب (Consequences)

إيجابية: عزل البيانات مطبق منذ التصميم — لا تعريض. سلبية: بلا VPC فعلي — التنفيذ بالقرارات.

## المخاطر (Risks)

Public Network Exposure (§26) — "Network Segmentation" تعالج حرفياً.

## الأثر الأمني (Security Impact)

جوهر القرار — العزل والقواعد السبعة قيود أمنية.

## الأثر التشغيلي (Operational Impact)

شبكة compose الحية كما هي — أي VPC بقرار.

## الأثر على الاختبار (Testing Impact)

ports الlocalhost الحية نمط العزل المحلي.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §28). — التفصيل: [D-111603](../engineering/infrastructure/network-architecture.md).
