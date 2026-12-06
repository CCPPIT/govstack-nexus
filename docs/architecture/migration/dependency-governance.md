| **عنوان الوثيقة** | حوكمة اعتماديات الترحيل (Migration Dependency Governance) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.7-MIG-006 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.7 |

## الغرض

تثبيت إدارة Migration Graph — اعتماديات صحيحة بلا دوران، وترتيب منظم لتغييرات العلاقات، ومعالجة معيارية للتعارضات.

## النطاق

- **يشمل:** الرسم البياني · القواعد الست · اعتماديات العبور بين الوحدات.
- **لا يشمل:** توليد ملفات الآن (D-33) · حوكمة التنفيذ الإنتاجي (MIG-016).

## التفاصيل التقنية

### 1) Migration Graph

يحتفظ نظام Django بعلاقات الاعتماد بين الملفات — مثال الخطة: سلسلة `organizations` (0001→0002→0003) وسلسلة `providers` (0001→0002_add_organization_fk→0003) — الرسم يحدد ترتيب التطبيق الوحيد الصحيح.

### 2) القواعد الست

تعريف **Dependencies بصورة صحيحة** · **تجنب Circular Dependencies** · تحديد **ترتيب تغييرات العلاقات بين Django Apps** · **مراجعة Migration Graph قبل الدمج** · معالجة **Conflicting Migrations بصورة منظمة** (دمج موثق لا عبث) · **لا حذف ملف ترحيل لمجرد ظهور تعارض دون فهم تاريخه** (حرفياً §7.2).

### 3) اعتماديات العبور بين الوحدات

في Modular Monolith **لا تتحول علاقات قاعدة البيانات إلى مبرر لتجاوز Bounded Context Boundaries** — التمييز الإلزامي بين **Database-level Foreign Key** و**Domain-level Dependency** و**Application-level Integration**، وكل علاقة تخضع لمراجعة **Data Ownership** وDDD Context Map (حرفياً §7.3 — اتساق C-17/PM-004/REP-012: FK عابر للسياق استثناء موثق لا قاعدة).

## الاعتماديات

- [PM-004](../persistence-model/bounded-context-data-ownership.md) — ملكية البيانات للسياقات.
- [REP-012](../repository-implementation/cross-context-data-access-rules.md) — ضوابط العبور العابر.
- ADR-1077-004 · ADR-1077-002.

## معايير القبول

- AC-06: إدارة الاعتماديات واضحة (القواعد الست + العبور).
- AC-22: الرسم البياني القائم سليم (ترحيلة وحيدة بلا تعارضات).

## المراجع

1. خطة MVB-PH10.7.7 (§7 إدارة الاعتماديات).
2. [repository-decisions](../repository/repository-decisions.md) — C-17 · C-20.
3. [MIG-020](cicd-validation-specification.md) — فحص الرسم البياني آلياً في CI.
