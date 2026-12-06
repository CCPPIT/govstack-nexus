# مصفوفة تتبع المتطلبات (Requirements Traceability Matrix)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مصفوفة تتبع المتطلبات — RTM |
| **معرف الوثيقة** | MVB-PH11.1.1-DERA-015 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.1 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

مصفوفة التتبع الكاملة (§22 حرفياً — DER-001..020) بأسلوب التحقق المعتمد وموثق التغطية — وفق §27 ("تتم مراجعة Requirements Traceability Matrix").

## النطاق

عشرون صفاً بمقابلة (المجال → طريقة التحقق الحرفية → الوثيقة المغطية → الحالة الفعلية).

## التفاصيل التقنية

### المصفوفة (§22 حرفياً + عمودا التغطية والحالة)

| المعرف | المجال المعماري | طريقة التحقق (حرفياً) | التغطية | الحالة الفعلية |
|---|---|---|---|---|
| DER-001 | Project Architecture | Architecture Review | [DERS](ders-development-environment-requirements.md) | موثق (خصائص + قدرات) |
| DER-002 | Workstation Environment | Inspection | [DERA-002](workstation-requirements.md) | موثق (موارد + برمجيات) |
| DER-003 | OS Compatibility | Compatibility Test | [DERA-003](os-compatibility-requirements.md) | موثق + فجوة .gitattributes |
| DER-004 | Runtime | Version Validation | DERS + DERA-004/005 | الأرقام المعلنة كما هي |
| DER-005 | Frontend | Build & Tests | [DERA-004](frontend-requirements.md) | 9/10 حي — E2E فجوة |
| DER-006 | Backend | Django Checks & Tests | [DERA-005](backend-requirements.md) | 22 passed حي |
| DER-007 | Database | Integration Tests | [DERA-006](database-requirements.md) | موثق — استراتيجية مؤجلة |
| DER-008 | Dependencies | Lockfile Validation | [DERA-007](dependency-management-requirements.md) | pnpm-lock 2946 — قفل بايثون معلق |
| DER-009 | Local Services | Service Health Checks | [DERA-008](local-services-requirements.md) | healthchecks قائمة |
| DER-010 | Containers | Container Validation | [DERA-009](containerization-requirements.md) | compose كما هو — بلا تشغيل |
| DER-011 | API | OpenAPI Validation | [DERA-010](api-development-requirements.md) | العقد قائم — الفحص الآلي فجوة |
| DER-012 | Testing | Test Execution | [DERA-011](testing-requirements.md) | 44 اختباراً حياً |
| DER-013 | Quality | Quality Gates | [DERA-012](code-quality-requirements.md) | 5 حية + 4 فجوات مسجلة |
| DER-014 | Configuration | Configuration Audit | [DERS](ders-development-environment-requirements.md) | القواعد الست بالأدلة |
| DER-015 | Security | Security Review | [DERA-013](security-requirements.md) | ثمانية تهديدات + مراقبة |
| DER-016 | Git | Repository Policy Review | [DERA-014](ci-requirements.md) | ثمانية + فجوتا الحماية والوسم |
| DER-017 | CI | Pipeline Execution | [DERA-014](ci-requirements.md) | 7/10 قائمة |
| DER-018 | Observability | Logging Review | [DERA-013](security-requirements.md) | سبعة بالحالات |
| DER-019 | Documentation | Documentation Review | [DERS](ders-development-environment-requirements.md) | ثلاثية الطبقات |
| DER-020 | Productivity | Developer Workflow Review | [DERS](ders-development-environment-requirements.md) | الثمانية بالأدلة |

### مراجعة المصفوفة

كل صف له موثق تغطية وحالة فعلية صريحة (حية/فجوة مسجلة/مؤجلة بقرار) — والفجوات كلها مرتبطة بسجل القرارات المفتوحة [DERA-016](open-decisions-register.md) — لا صف بلا موثق ولا حالة.

## الاعتماديات

كل وثائق DERA-001..014 · [تقرير التحليل DERA-017](requirements-analysis-report.md).

## معايير القبول

- **AC-15**: إعداد Requirements Traceability Matrix — العشرون صفاً أعلاه بالتغطية.
- **AC-17**: مراجعة المتطلبات واعتمادها — معلقة ببوابة §27 (بانتظار الاعتماد).

## المراجع

1. [DERS الوثيقة الأم](ders-development-environment-requirements.md).
2. مواصفة المرحلة (§22 الحرفية).
