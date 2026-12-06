# مراجعة معمارية Infrastructure (Infrastructure Architecture Review)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مراجعة معمارية البنية التحتية — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.1-DOC-01 |
| **الخرج المرتبط** | ARD-001 — Infrastructure Architecture Review |
| **الإصدار / الحالة** | 1.0 — Proposed (بانتظار اعتماد الأساس المعماري) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.1 — مراجعة معمارية البنية التحتية |

## الغرض

مراجعة وتصميم معمارية Infrastructure **قبل أي Persistence Components**: اعتماد الخيارات المرجعية (§3) على أدلة من المراحل السابقة، ومراجعة المجالات الخمسة عشر (§2)، دون تنفيذ Models أو تشغيل Migrations (§21 حرفياً).

## النطاق

- **يشمل:** جدول الخيارات المرجعية المعتمَدة، مراجعة AR-001..AR-015، الإسناد إلى القرارات والأدلة.
- **لا يشمل:** أي ملف كود أو Schema (ممنوع صراحة — البوابة تسبق 10.7.2).

## التفاصيل التقنية

### 1) جدول الخيارات المرجعية (§3) — قرار المراجعة

| الخيار | القرار | الإسناد والأدلة |
|---|---|---|
| Application Architecture = Modular Monolith | ✅ معتمد سابقاً | ADR-0002/adr-0003 + 10.5 DOC-01 (الوحدة المرجعية) |
| Domain Design = DDD | ✅ معتمد سابقاً | 10.6 DOC-01..08 (الاستراتيجية والمعايير والثوابت) |
| Code Organization = Clean Architecture | ✅ معتمد سابقاً | 10.5 DOC-03 + الفحص المزدوج (10.6 ممتد) |
| Backend/API Framework = Django + DRF | ✅ معتمد سابقاً | 10.5 DOC-05 + توافق المكدس §6 (5.2.20 × 3.16.1) |
| ORM = Django ORM | ✅ معتمد هنا | ADR-1071-004 (العزل) — الكود المرجعي منفذ به |
| Database = PostgreSQL | ✅ معتمد هنا | ADR-1071-003 — القرارات السبعة المعلقة لـ 10.7.2 |
| Persistence Strategy = Context-Oriented | ✅ معتمد هنا | ADR-1071-002 (ملكية السياق بجداوله المسبوقة) |
| Repository Pattern = Selective | ✅ معتمد هنا | ADR-1071-005 — متسق مع 10.6 DOC-12 (لا Generic) |
| Transactions = Explicit Boundaries | ✅ معتمد هنا | ADR-1071-007 — متسق مع 10.6 DOC-14 |
| External Integrations = Adapter Pattern | ✅ معتمد هنا | ADR-1071-011 — عبر هيكل integrations/ (المرحلة 10) |
| Database Separation = Logical Module Ownership | ✅ معتمد هنا | ADR-1071-002 — قاعدة واحدة، ملكية منطقية |

### 2) مراجعة المجالات الخمسة عشر (AR-001..AR-015) — الخلاصات

| المجال | الخلاصة | الوثيقة التفصيلية |
|---|---|---|
| AR-001 أسلوب المعمارية | Modular Monolith مستقر — لا Microservices مبكراً (R-09) | DOC-02 |
| AR-002 اتجاه الاعتماد | مفروض آلياً منذ 10.5/10.6 — يمتد للبنية التحتية | DOC-02 |
| AR-003 حدود التخزين | أربع حدود (Persistence/Transactions/Integration/Support) | DOC-01 §4 أدناه |
| AR-004 استراتيجية ORM | Django ORM داخل Infrastructure بلا تسرب — قواعد معتمدة | DOC-05 |
| AR-005 استراتيجية المستودعات | Selective — عند حاجة Aggregate حقيقية | DOC-06 |
| AR-006 استراتيجية الـ Mapping | Selective Mapping مع تسوية C-14 للمرجع القائم | DOC-07 |
| AR-007 ملكية البيانات | ملكية منطقية بسياق — جداول مسبوقة باسم الوحدة | DOC-03 |
| AR-008 استراتيجية المعاملات | حدود صريحة لحالة الاستخدام — بلا Django في Domain | DOC-08 |
| AR-009 Unit of Work | الخيار A (Django atomic) افتراضياً — التجريد عند المبرر | DOC-09 |
| AR-010 استراتيجية الاستعلامات | Query Services للقراءات المعقدة — بلا CQRS موزع | DOC-10 |
| AR-011 استراتيجية Migrations | حوكمة كاملة — لا migrate آمناً تلقائياً | DOC-11 |
| AR-012 Adapter خارجي | Port/Adapter — لا SDK في Domain | DOC-12 |
| AR-013 الموثوقية | Retry/Timeout/Idempotency — قواعد 10.5 قائمة | DOC-12 + 10.5 DOC-12 |
| AR-014 الأمن | 10 عناصر — الأغلب قائم؛ الأدوار القصوى في 10.7.2 | DOC-13 |
| AR-015 الاختبار | إستراتيجية Persistence Testing (تُنفذ في 10.7.15) | 10.7 §18 + DOC-16 لاحقاً |

### 3) المعمارية المنطقية (§4.1) — التصميم المعتمد

```
PRESENTATION
    │
    ▼
APPLICATION
    │
    ▼
DOMAIN   ←── Domain Contracts
    │
    ▼
INFRASTRUCTURE
    +---------------+---------------+
    │               │               │
    ▼               ▼               ▼
Persistence    Transactions     Adapters
    │               │               │
    ▼               ▼               ▼
Django ORM     Django DB      External APIs
    │
    ▼
PostgreSQL
```

القاعدة الحاكمة للقراءة: كل سهم اعتماد يتجه نحو الطبقات الداخلية حصراً (§4.2 — Mandatory Rule)، والمجال يُعرِّف العقود (Domain Contracts) بينما البنية التحتية تنفذها — التنفيذ المرجعي: identity_access بالفحص المزدوج.

### 4) حدود البنية التحتية الأربع (§5)

| الحد | المسؤوليات | الموضع المرجعي |
|---|---|---|
| Persistence | Models · Queries · تنفيذ المستودعات · Mapping · Constraints · Migrations | infrastructure/persistence/ (النموذج: identity_access) |
| Transactions | Atomic · دورة الحياة · Commit/Rollback · الاتساق · التزامن | adapters المعاملات (10.7.8) |
| External Integration | عملاء API الخارجي · المصادقة · التحويل · Timeouts · Retry | infrastructure/external_services/ |
| Infrastructure Support | Logging Adapters · Storage · Cache · Monitoring | shared/infrastructure/ + integrations/ |

## الاعتماديات

- [../backend/backend-architecture.md](../backend/backend-architecture.md) · [../domain/dependency-rules.md](../domain/dependency-rules.md).
- [../../decisions/ADR-1071-001-infrastructure-style.md](../../decisions/ADR-1071-001-infrastructure-style.md) — سلسلة ADR-1071.

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| مراجعة Architecture السابقة + توثيق الحدود | جدول الخيارات بالأدلة + المجالات الخمسة عشر + الحدود الأربع |

## المراجع

1. خطة MVB-PH10.7.1 (§2، §3، §4، §5، §21).
2. [../../validation/phase-10.7.1-validation-report.md](../../validation/phase-10.7.1-validation-report.md).
