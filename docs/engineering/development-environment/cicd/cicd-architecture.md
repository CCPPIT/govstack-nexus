# معمارية CI/CD والتسليم المستمر — CI/CD Architecture

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية CI/CD (D-111501 — §1..§5) |
| **معرف الوثيقة** | MVB-PH11.1.15-D-111501 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## الغرض

توثيق هندسة دورة حياة بناء البرمجيات وتسليمها ونشرها (Software Delivery Lifecycle) — **"لا تقتصر CI/CD على تشغيل الاختبارات أو تنفيذ أمر Deployment، بل تمثل منظومة هندسية"** — والهدف الحاكم: **"بناء مسار موثوق يسمح بتحويل التغييرات البرمجية إلى إصدارات قابلة للتتبع والتحقق والنشر وفق ضوابط واضحة"** — بالحرفية: **"هذا تصور مستهدف، وليس وصفاً للبنية الحالية"** — بجرد فعلي.

## النطاق

الأهداف الاثنا عشر · الثلاثية CI/CD/CD · المخطط والمكونات · فئات الـPipeline.

## التفاصيل التقنية

### 1) الأهداف الهندسية (§2 — CD-001..012)

| ID | Objective | Description |
|---|---|---|
| CD-001 | CI/CD Architecture | تصميم هندسة CI/CD |
| CD-002 | Build Automation | أتمتة عمليات Build |
| CD-003 | Artifact Management | إدارة ملفات البناء |
| CD-004 | Release Engineering | هندسة الإصدارات |
| CD-005 | Environment Promotion | ترقية الإصدارات بين البيئات |
| CD-006 | Deployment Automation | تصميم النشر الآلي |
| CD-007 | Deployment Governance | حوكمة عمليات النشر |
| CD-008 | Rollback Strategy | استراتيجية التراجع |
| CD-009 | Release Traceability | تتبع الإصدارات |
| CD-010 | Deployment Security | تأمين عمليات النشر |
| CD-011 | Configuration Management | إدارة إعدادات البيئات |
| CD-012 | Operational Validation | التحقق بعد النشر |

### 2) الثلاثية (§3) والتوصية الحاكمة

CI (الدمج المتكرر بالتحقق الآلي — **"اكتشاف المشكلات مبكراً قبل دمج التغييرات"**) · Continuous Delivery (**"تجهيز كل تغيير مستوفٍ لشروط الجودة ليكون قابلاً للإصدار والنشر، مع الاحتفاظ بموافقة بشرية أو إجراء اعتماد قبل Production Deployment"**) · Continuous Deployment — **والحرفية: "هذه استراتيجية أكثر تقدماً، وليست افتراضاً مناسباً لكل نظام حكومي"** — **والتوصية الأولية الحاكمة: "اعتماد Continuous Delivery كتصور مبدئي، مع إبقاء Production Deployment خاضعاً لموافقة صريحة وسياسة Release Governance"** — والجرد الحي: CI منفذ فعلاً (ci.yml — Checkout · Dependency Validation frozen · Quality · Type · Unit ×2 · Build Validation — نمط §3.1 التسع).

### 3) المخطط والمكونات (§4) وفئات الـPipeline (§5)

المخطط المعماري (Source → PR/Merge → CI → Builds الثلاثية → Tests → Security → Gates → Artifacts → Registry → Release Management → Promotion (Testing/Staging/Production) → Post-Deployment Validation → Release Monitoring) — **"هذا تصور مستهدف، وليس وصفاً للبنية الحالية"** — والمكونات الاثنا عشر (Git Repository · CI Runner · Build Engine · Test Engine · Security Scanner · Artifact Registry · Container Registry · Release Manager · Deployment Engine · Environment Manager · Monitoring Platform) — **ومبدأ الفصل الحاكم: "لا ينبغي دمج جميع العمليات في Workflow ضخم يصعب فهمه وصيانته"** — والفئات الثمانية (PR · Main Branch · Build · Security · Release · Deployment · Scheduled · Recovery) بصفاتها الست (Modular · Reusable · Independently Observable · Secure · Versioned · Auditable) — والجسد: workflows = ci.yml الوحيد (فحص آلي — فئات البناء/النشر بقراراتها).

## الاعتماديات

[../testing/automation/ci-pipeline-architecture.md](../testing/automation/ci-pipeline-architecture.md) — D-111408 السلفي · [../containers/docker-architecture.md](../docker-architecture.md) — سلف الحاويات · قرار ADR-111501/111502.

## معايير القبول

AC-01 (توثيق CI/CD Architecture) — هذه الوثيقة · AC-02 (توضيح الفرق بين CI وContinuous Delivery وContinuous Deployment) — الثلاثية بالجدول والتوصية · AC-03 (تحديد Pipeline Categories) — الثمانية والمبدأ.

## المراجع

- [../../../../../.github/workflows/ci.yml](../../../../.github/workflows/ci.yml) — الحي المجمد · [build-strategy.md](build-strategy.md) — D-111502 · قرار ADR-111501/111502.
