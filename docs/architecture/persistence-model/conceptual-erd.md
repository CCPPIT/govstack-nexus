# المخطط المفاهيمي للعلاقات (Conceptual ERD)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | ERD المفاهيمي — الملكية والسياقات والتجمعات — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.4-PM-016 |
| **الخرج المرتبط** | PM-016 — خطوة 10.7.4.11 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.7.4 — تصميم نموذج Persistence |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

إنتاج ERD المفاهيمي: السياقات المالكة والتجمعات داخل كل سياق والمراجع العابرة المقصودة — بمستوى المفاهيم لا الأعمدة.

## النطاق

- **يشمل:** خريطة السياقات، التجمع المرجعي، المراجع العابرة.
- **لا يشمل:** جداول أو أعمدة (→ PM-017/018)؛ سياقات غير معتمدة تفصيلياً.

## التفاصيل التقنية

### 1) خريطة الملكية المفاهيمية

```
GOVSTACK NEXUS — ملكية بيانات بالسياقات (نشر واحد، ملكية منطقية)
│
├── Identity & Access  ✅ معتمد مرجعياً  ── [Aggregate: User (root)]
├── Organizations       ⏳ مرشح          ── [Aggregate: Organization (مرشح)]
├── Providers           ⏳ مرشح          ── [Aggregate: Provider (مرشح)]
├── Marketplace Catalog ⏳ مرشح          ── [Aggregate: CatalogEntry (مرشح)]
├── Building Blocks     ⏳ مرشح          ── [Aggregate: BuildingBlock (مرشح)]
├── Service Design      ⏳ مرشح          ── [Aggregate: ServiceBlueprint (مرشح)]
├── Block Composition   ⏳ مرشح          ── [Aggregate: CompositionPlan (مرشح)]
├── Interoperability    ⏳ مرشح          ── [Aggregate: CompatibilityRecord (مرشح)]
├── Compliance          ⏳ مرشح          ── [Aggregate: Assessment (مرشح)]
├── References          ⏳ مرشح          ── [البيانات المرجعية المشتركة]
├── Sandbox             ⏳ مرشح          ── [Aggregate: SandboxDefinition (مرشح)]
├── Deployments         ⏳ مرشح          ── [Aggregate: DeploymentPlan (مرشح)]
├── Workflows           ⏳ مرشح          ── [Aggregate: WorkflowDefinition (مرشح)]
├── Notifications       ⏳ مرشح          ── [Aggregate: Notification (مرشح)]
└── Audit & Governance  ⏳ مرشح          ── [Aggregate: AuditRecord (مرشح)]
```

### 2) المراجع العابرة المقصودة (مفاهيمياً)

المرجع العابر الوحيد القائم تصميمياً: سياقات مستقبلية (Organizations/Compliance/…) → **معرّف User (UUID مستقر)** — عبر معرّفات مستقرة وعقود تطبيق، **لا FK عابر** (ADR-1073-006)؛ مثال العضوية في الخطة (OrganizationMembership بحقل account_id) يفسر **حمل معرّف** لا مفتاحاً أجنبياً عابراً — وملاحظة الخطة صارمة: المثال لا يثبت نموذج الهوية أو سياسة العضوية أو نموذج المستأجر.

### 3) عقد التحقق المفاهيمي (§22.1)

كل علاقة لها مالك واضح ✓ · لا اعتماديات دورانية عارضة (فاحص دوران الوحدات آلياً) ✓ · العابرة للسياقات مقصودة وموثقة ✓ · حدود اتساق التجمعات محترمة ✓.

## الاعتماديات

- [data-ownership-matrix.md](data-ownership-matrix.md) — المصفوفة.
- [../../decisions/ADR-1074-004-bounded-context-data-ownership.md](../../decisions/ADR-1074-004-bounded-context-data-ownership.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| ERD المفاهيمي مراجَع | §1/§2/§3 (AC-18 §25) |

## المراجع

1. خطة MVB-PH10.7.4 (§22).
2. [logical-erd.md](logical-erd.md) — المستوى المنطقي.
