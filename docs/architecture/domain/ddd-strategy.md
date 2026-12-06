# مواصفة استراتيجية DDD (Domain Strategy Document)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | استراتيجية التصميم المدفوع بالمجال — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.6-DOC-01 |
| **الخرج المرتبط** | DA-001 — Domain Strategy Document |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.6 — هندسة طبقات Domain وApplication |

## الغرض

تثبيت استراتيجية DDD للمنصة: تعريف المجال، المبادئ الاستراتيجية والتكتيكية، والمبدأ الحاكم — **استقلال منطق الأعمال عن البنية التحتية وآليات العرض**.

## النطاق

- **يشمل:** المجال الأساسي، مفاهيم DDD الاستراتيجية والتكتيكية المعتمدة، ربطها بالتنفيذ القائم.
- **لا يشمل:** تفاصيل السياقات (DOC-03/04) والنموذج (DOC-06/07).

## التفاصيل التقنية

### 1) المجال الأساسي المعتمد

**Government Digital Service Engineering** — هندسة وتصميم وتركيب وتقييم الخدمات الحكومية الرقمية. النظام يفهم المجال الحكومي وعملياته ومتطلباته وأنظمته — لا مجرد استقبال نماذج وتخزينها.

### 2) المفاهيم الاستراتيجية المعتمدة (§3.2)

| المفهوم | الاعتماد في المنصة |
|---|---|
| Domain / Subdomain | المجال الكلي يتقسم Subdomains — التصنيف في DOC-02 |
| Core Domain | المجال الذي يمنح المنتج قيمته — فرضية Discovery موثقة |
| Bounded Context | حدود نموذج مستقل — الفهرس في DOC-03 |
| Context Map | خريطة العلاقات — DOC-04 |
| Ubiquitous Language | قاموس المصطلحات الموحد — DOC-05 |

### 3) المفاهيم التكتيكية المعتمدة (§3.3) — حالة التنفيذ

| المفهوم | الأساس المنفذ (shared/domain/base.py) |
|---|---|
| Entity | صنف Entity (هوية id + مساواة/تلبيد بالهوية) |
| Value Object | صنف ValueObject (frozen — ثابت، مساواة وتلبيد بالقيم) |
| Aggregate / Root | صنف AggregateRoot (مخزن أحداث + register_event + collect_events) |
| Repository | عقد ABC نقي (نموذج: UserRepository) |
| Domain Service | خدمات مجال نقية (نموذج: PasswordPolicy/PasswordHasher عقد) |
| Domain Event | صنف DomainEvent (frozen — aggregate_id + occurred_at) |
| Domain Invariant | داخل كائنات القيمة ودوال المصنع (يُحقّق ويرفع DomainError) |
| Factory | دوال مصنع على الكيان (نموذج: User.register) |

### 4) المبدأ الحاكم (حرفي §1)

**Business Logic must be independent of infrastructure and delivery mechanisms** — قواعد الأعمال لا تعتمد Django ORM أو HTTP أو PostgreSQL أو واجهة المستخدم؛ والفرض آلي عبر الفحص المعماري المزدوج (DOC-15).

## الاعتماديات

- [domain-classification.md](domain-classification.md) · [../backend/ddd-module-standards.md](../backend/ddd-module-standards.md).
- [../../validation/phase-10.6-validation-report.md](../../validation/phase-10.6-validation-report.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| تحديد Domain Strategy | المجال + المفاهيم بجدول التنفيذ + المبدأ الحاكم |

## المراجع

1. خطة MVB-PH10.6 (§1، §3).
2. [../../../apps/backend/shared/domain/base.py](../../../apps/backend/shared/domain/base.py) — الأساسات المنفذة.
