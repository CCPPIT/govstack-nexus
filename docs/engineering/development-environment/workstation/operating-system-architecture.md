# معمارية نظام التشغيل (Operating System Architecture)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية نظام التشغيل لمحطة العمل |
| **معرف الوثيقة** | MVB-PH11.1.2-WSA-002 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

معمارية نظام التشغيل (§4): **"Windows هو نظام التشغيل المستهدف لمحطة العمل في هذا التصميم"** — **"يجب ألا يصبح المشروع مرتبطاً بنظام Windows فقط"** (§4.2 حرفياً) — وتقييم WSL2 (§4.3).

## النطاق

الدعم التسعة وجدول التوافق وتقييم WSL2 — **بلا تمكين WSL2 ولا تعديل إعدادات** (§23 حرفياً: Enabling WSL2 · Changing Windows Security Settings محظوران).

## التفاصيل التقنية

### دعم Windows (§4.1 حرفياً — تسعة)

Windows-compatible Development Tools · PowerShell Automation · Git Operations · Node.js Development · Python Development · PostgreSQL Connectivity · Docker Desktop Compatibility · Browser-Based Testing · Linux-Compatible Deployment Workflow.

### جدول توافق Windows/Linux (§4.2 حرفياً)

| المجال | Windows | Linux |
|---|---|---|
| Frontend Development | Supported | Supported |
| Backend Development | Supported | Supported |
| Git | Supported | Supported |
| Python | Supported | Supported |
| PostgreSQL Client | Supported | Supported |
| Docker | Supported | **Supported, subject to setup** |
| CI Execution | **Not assumed** | **Candidate** |
| Production Runtime | **Not assumed** | **Candidate** |

— والأدلة الفعلية: CI يعمل على Ubuntu فعلياً (python 3.12 · node 20) كدليل جزئي حي — وProduction Runtime خارج النطاق (D-43/D-44).

### تقييم WSL2 (§4.3 حرفياً)

| الفوائد المحتملة (أربع) | التحديات (أربعة) |
|---|---|
| Linux-compatible tooling | استهلاك إضافي للذاكرة والتخزين |
| تقارب أكبر مع Linux Runtime | إدارة ملفات المشروع بين Windows وLinux |
| استخدام Linux shell عند الحاجة | اختلاف مسارات الملفات والصلاحيات |
| تحسين توافق بعض أدوات الحاويات والتطوير | تعقيد إضافي عند إدارة Docker وNetworking |

**Decision حرفياً: WSL2 — PENDING EVALUATION. "لا يُفترض أنه ضروري قبل معرفة متطلبات المشروع والجهاز"** — وسؤال §23 (DERS-016: "هل يحتاج المشروع إلى WSL2؟") يبقى مفتوحاً — ولا تمكين في هذه المرحلة (§23).

## الاعتماديات

[ADR-11121 نظام تشغيل المحطة](../../../decisions/ADR-11121-workstation-operating-system.md) · [ADR-11122 استراتيجية Windows](../../../decisions/ADR-11122-windows-development-strategy.md) · [ADR-11123 تبنّي WSL2](../../../decisions/ADR-11123-wsl2-adoption.md) · [DERS-003 توافق OS](../requirements/os-compatibility-requirements.md).

## معايير القبول

- **AC-02**: تحديد Operating System Requirements — الدعم التسعة والجدول وتقييم WSL2 أعلاه.
- **AC-19**: مراجعة Compatibility — جدول §4.2 بأحكامه الحرفية (Supported · subject to setup · Not assumed/Candidate).

## المراجع

1. [مواصفة المحطة WSA-001](workstation-architecture-specification.md).
2. [تقييم الحاويات WSA-011](container-tooling-assessment.md) (متطلب WSL2 ضمن تقييم Docker).
