# مواصفة متطلبات بيئة التطوير — DERS (Development Environment Requirements Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة متطلبات بيئة التطوير (DERS) — الوثيقة الأم |
| **معرف الوثيقة** | MVB-PH11.1.1-DERA-001 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.1 — ضمن 11.1 (معتمدة ببوابة §22) وضمن MVB-PH11 (معتمدة ببوابة §26) |

## الغرض

الهدف الحرفي §1: **"تحديد وتحليل جميع المتطلبات التقنية والتشغيلية والأمنية اللازمة لإنشاء Development Environment احترافية"** — وقبل اختيار الأدوات أو تثبيت الخدمات يجب أن نعرف التسعة: المكونات المطوَّرة · الأدوات لكل مكوّن · الخدمات المحلية · تواصل المكونات · متطلبات الأجهزة والموارد · عزل البيئات · اختبار النظام · أمن البيئة · **ضمان إعادة إنشاء البيئة** — **والنتيجة المستهدفة: Development Environment Requirements Specification (DERS)** — هذه الوثيقة.

## النطاق

مجالات هندسة المتطلبات العشرون (§2 — DER-001..020) وخريطة تغطيتها:

| مجال DER | تغطيته |
|---|---|
| DER-001 متطلبات تطوير المشروع | هذه الوثيقة (§3) |
| DER-002 متطلبات جهاز المطور | [DERA-002](workstation-requirements.md) |
| DER-003 متطلبات نظام التشغيل | [DERA-003](os-compatibility-requirements.md) |
| DER-004 متطلبات بيئات التشغيل | هذه الوثيقة (جدول التشغيل) + DERA-004/005 |
| DER-005 متطلبات تطوير الواجهة | [DERA-004](frontend-requirements.md) |
| DER-006 متطلبات تطوير الخلفية | [DERA-005](backend-requirements.md) |
| DER-007 متطلبات تطوير القاعدة | [DERA-006](database-requirements.md) |
| DER-008 متطلبات إدارة الاعتماديات | [DERA-007](dependency-management-requirements.md) |
| DER-009 متطلبات الخدمات المحلية | [DERA-008](local-services-requirements.md) |
| DER-010 متطلبات الحاويات | [DERA-009](containerization-requirements.md) |
| DER-011 متطلبات تطوير الـAPI | [DERA-010](api-development-requirements.md) |
| DER-012 متطلبات الاختبار | [DERA-011](testing-requirements.md) |
| DER-013 متطلبات جودة الكود | [DERA-012](code-quality-requirements.md) |
| DER-014 متطلبات تهيئة البيئات | هذه الوثيقة (قسم التهيئة) |
| DER-015 متطلبات الأمن | [DERA-013](security-requirements.md) |
| DER-016 متطلبات التحكم بالإصدارات | [DERA-014](ci-requirements.md) (قسم التحكم) |
| DER-017 متطلبات CI | [DERA-014](ci-requirements.md) |
| DER-018 متطلبات السجلات والمراقبة | [DERA-013](security-requirements.md) (قسم المراقبة) |
| DER-019 متطلبات التوثيق | هذه الوثيقة (قسم التوثيق) |
| DER-020 متطلبات إنتاجية المطور | هذه الوثيقة (قسم الإنتاجية) |

## التفاصيل التقنية

### خصائص المشروع (§3.1 حرفياً — أربعة عشر صفاً)

| الخاصية | المتطلب المقترح | الدليل الفعلي |
|---|---|---|
| Project Type | Global Digital Government Engineering Platform | سياق المشروع (سجلات 10.1) |
| Product Name | GOVSTACK NEXUS | اسم المشروع |
| Architecture | Modular Monolith | ADR-0002/adr-0003 معتمدان |
| Domain Architecture | Domain-Driven Design | حدود Bounded Contexts (adr-0004) |
| Application Architecture | Clean Architecture | الطبقات الأربع (فاحص الطبقات) |
| Integration Strategy | API-First | ADR-0005/adr-0005 |
| Frontend | Next.js + React | apps/web (قائم) |
| Backend | Django + DRF | apps/backend (قائم) |
| Database | PostgreSQL | حاوية التطوير القائمة (مقترح) |
| Workspace | Monorepo | REP-001/REP-005 معتمدان |
| Primary Interface | Web Application | apps/web |
| Languages | English + Arabic | packages/i18n (locales: ar · en) |
| Development Platform | Windows-compatible | سكربتات PowerShell + Makefile ببديل Windows |
| Deployment Strategy | **Pending Architecture Decision** | سجل القرارات المفتوحة [DERA-016](open-decisions-register.md) |

### قدرات التطوير (§3.2 حرفياً — عشر)

Government Service Design · Building Block Composition · Marketplace · Provider Management · Interoperability Intelligence · Compliance Evaluation · AI Government Architect · Government Sandbox · Deployment Management · Audit & Governance — **"هذه مجالات المنتج المستهدفة وليست كلها ضمن نطاق التنفيذ الحالي"** (حرفياً) — والبيئة تصمم لاستيعابها دون تنفيذ أي منها الآن (المحظور الأحد عشر — D-43/D-44).

### متطلبات بيئات التشغيل (DER-004 — بالأدلة المعلنة)

| التشغيل | المتطلب | الدليل المعلن |
|---|---|---|
| Node.js | ≥20.11.0 | engines (package.json) — CI: node-version 20 |
| pnpm | 9.15.9 مثبت-صراحة | packageManager (package.json) |
| Python | ≥3.12 | README — CI: python-version "3.12" |
| PostgreSQL | 16 (حاوية التطوير) | postgres:16-alpine (compose) |
| Git | ≥2.40 | README |
| مدير بايثون | **Pending Decision (uv / Poetry)** | سجل القرارات المفتوحة |

—"لا يتم اعتماد أرقام الإصدارات قبل مراجعة التوافق الفعلي" (عرف §5 المرحلة 11) — الأرقام المعلنة سجلات قائمة لا اعتمادات جديدة.

### متطلبات تهيئة البيئات (DER-014 — §15 حرفياً)

| البيئة | التهيئة | الدليل الفعلي |
|---|---|---|
| Development | تهيئة المطور المحلي | settings/development.py + .env المحلي + environments/development placeholder |
| Testing | تهيئة الاختبارات الآلية | settings/testing.py (SQLite :memory:) |
| Staging | تهيئة ما-قبل-الإنتاج | environments/staging placeholder — staging.py غائبة تصميمياً |
| Production | تهيئة الإنتاج الآمنة | settings/production.py (رفض الإقلاع الناقص) + environments/production placeholder |

المتطلبات الست (§15 حرفياً): Environment Variables · Configuration Validation · Secret Isolation · Safe Defaults · Environment-Specific Settings · **No Committed Secrets** — الأدلة: .env.example ([مطلوب]/[اختياري]) ورفض-إقلاع الإنتاج وصفر أسرار مدققاً.

### متطلبات التوثيق (DER-019) والإنتاجية (DER-020 — §20 حرفياً)

تقليل الأعمال اليدوية المتكررة عبر الثمانية: Documented Setup · Consistent Commands · Automated Validation · Clear Error Messages · Fast Local Feedback · Workspace Task Automation · Troubleshooting Documentation · Reproducible Environment Setup — **"يجب أن تكون الأوامر موحدة وموثقة، وأن تعمل على Windows بصورة صحيحة"** — والأدلة: README + Makefile (ROOT-011) ببديل dev-commands.ps1 الرسمي + سكربتات ×3 + التوثيق ثلاثي الطبقات (README · docs/engineering · docs/decisions).

### تصنيف الأولويات MoSCoW (§21 حرفياً)

| المتطلب | الأولوية |
|---|---|
| Git & Repository Access | **Must Have** |
| Node.js & Frontend Runtime | **Must Have** |
| Python & Backend Runtime | **Must Have** |
| Dependency Isolation | **Must Have** |
| PostgreSQL Development Strategy | **Must Have** |
| Environment Configuration | **Must Have** |
| Basic Automated Testing | **Must Have** |
| Code Quality Checks | **Must Have** |
| Docker | **Should Have — Pending Evaluation** |
| CI Pipeline | **Should Have** |
| Redis | **Could Have** |
| Celery | **Could Have** |
| Kubernetes | **Won't Have Now** |
| Production Cloud Infrastructure | **Won't Have Now** |

## الاعتماديات

[معمارية بيئة التطوير DEA-001](../development-environment-architecture.md) (معتمدة ببوابة §22) · سلسلة ADR-11101..11115 · وثائق DEV-DEL-001..020 (المرحلة 11) · [مصفوفة التوافق DEV-003](../../devops/toolchain-compatibility-matrix.md).

## معايير القبول

- **AC-01**: تحديد متطلبات المشروع التطويرية — جدول الخصائص والقدرات والتشغيل أعلاه.
- **AC-02/07/14/15/16**: عبر وثائقها (DERA-002/007/014/015/016).

## المراجع

1. [مصفوفة التتبع DERA-015](requirements-traceability-matrix.md) — DER→DERA بالكامل.
2. [سجل القرارات المفتوحة DERA-016](open-decisions-register.md) — العشرة §23.
3. [تقرير التحليل DERA-017](requirements-analysis-report.md) — بوابة §27.
