# مواصفة CQRS-Lite (CQRS-Lite Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة CQRS-Lite |
| **معرف الوثيقة** | MVB-PH10.7.10-QS-003 |
| **الإصدار / الحالة** | v1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق الهندسة — GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH10.7.10 |

## الغرض

اعتماد نهج **CQRS خفيف (CQRS-Lite)** فصل مسؤوليات الأمر والاستعلام — Command Query Responsibility Segregation — على مستوى **مفاهيمي داخل تطبيق واحد**، مع رفض صريح البنية الموزعة المبكرة (§5).

## النطاق

الفصل المفاهيمي وجدول الرفض الستة فقط — لا بنية موزعة ولا قواعد منفصلة (§25) — وتفعيل أي بنية قراءة منفصلة لاحقاً بمتطلبات مقاسة (D-36).

## التفاصيل التقنية

### 1) النموذج المقترح (§5.1 حرفياً)

```
APPLICATION
     ├── COMMAND SIDE (جانب الأمر)
     │     Command Handler → Domain Aggregate → Write Repository → Database
     └── QUERY SIDE (جانب الاستعلام)
           Query Handler → Query Service → Read Projection → Database
```

الفصل **مفاهيمي للمسؤوليات**: تغيير حالة التطبيق مقابل استرجاع بيانات التطبيق — لا فصل فيزيائي.

### 2) القرار الابتدائي — الستة المرفوضة (§5.2 حرفياً)

المعمارية الابتدائية **لا تتطلب**:

1. **قواعد قراءة وكتابة منفصلة** (Separate read and write databases).
2. **Event Sourcing**.
3. **Message Brokers مخصصة** (اتساق D-21 — لا وسيط قبل أول مستهلك).
4. **بنية CQRS موزعة** (Distributed CQRS infrastructure).
5. **خدمات قراءة منفصلة النشر** (Independently deployed read services).
6. **Materialized Views إلزامية**.

- **قاعدة PostgreSQL مشتركة** تدعم الحملين (قراءة/كتابة) ابتداءً — حرفياً §5.2.
- البنية القرائية المنفصلة تُدرس **لاحقاً فقط إذا بررت متطلبات مقاسة** (قياس لا افتراض — اتساق ORM-013/D-34/D-35).
- استخدام CQRS **ليس مبرراً لإدخال أنظمة موزعة غير ضرورية** (anti-pattern §20 حرفياً).

### 3) توطين الفصل في الوحدات

جانب الأمر: `handlers/` القائمة (نمط register_user) — جانب الاستعلام: عقود القراءة في طبقة التطبيق + خدمات البنية عند التفعيل (D-32/D-36) — الفصل يظهر في **الملكية والحدود** لا في بنية جديدة.

## الاعتماديات

- [../repository-implementation/read-write-separation-specification.md](../repository-implementation/read-write-separation-specification.md) — REP-009/ADR-1076-008 (الجذر).
- [../transaction/transaction-boundary-design.md](../transaction/transaction-boundary-design.md) — TX-002 (حدود الكتابة).
- [ADR-10710-003](../../decisions/ADR-10710-003-cqrs-lite-strategy.md).

## معايير القبول

- AC-03: نطاق CQRS-Lite معرف صراحة (النموذج §5.1 أعلاه).
- AC-04: **لا بنية CQRS موزعة غير ضرورية مفترضة** (القائمة المرفوضة الستة حرفياً).
- أي تجاوز للقائمة يتطلب متطلبات مقاسة + قرار ADR مستقبلي (D-36).

## المراجع

1. مواصفة المرحلة 10.7.10 (§5).
2. [repository-decisions.md](../repository/repository-decisions.md) — D-21/D-36.
