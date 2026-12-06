# دليل انضمام المطور — Developer Onboarding Guide

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | دليل الانضمام (LDW-013 — الخرج LDW-D13 · §18) |
| **معرف الوثيقة** | MVB-PH11.1.8-LDW-013 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.8 — ضمن 11.1 |

## الغرض

توثيق دليل المطور الجديد (§18) — بهدف الانضمام الحرفي: **"يجب أن يستطيع مطور جديد فهم كيفية تجهيز المشروع وتشغيله والتحقق منه باستخدام دليل موحد، دون الاعتماد على تعليمات شفهية غير موثقة"** — بجسد توثيق قائم غني.

## النطاق

المتطلبات الأربعة عشر · الهدف الحرفي · الجسد.

## التفاصيل التقنية

### 1) التوثيق المطلوب (§18 — الأربعة عشر حرفياً) مقابل الجسد القائم

| # | Required Documentation | الجسد القائم |
|---|---|---|
| 1 | Development Environment Prerequisites | [../workstation/workstation-architecture-specification.md](../workstation/workstation-architecture-specification.md) + setup-dev الفحص |
| 2 | Repository Setup | README + .editorconfig + pre-commit |
| 3 | Runtime Installation Guide | WSA-011 (الإصدارات) + BE-002/FE-002 |
| 4 | Configuration Guide | .env.example (9 مجموعات موثقة تعليقاً عربياً) |
| 5 | Dependency Installation Guide | Makefile install / dev-commands install |
| 6 | Database Setup | DBE-001..020 (البيئة المعتمدة بلصق) |
| 7 | Container Setup | CON-001..016 (11.1.7 المعتمدة بلصق) |
| 8 | Starting the Application | Makefile dev + dev-up.ps1 (الخطوات الثلاث) |
| 9 | Running Tests | Makefile test + docs الاختبار (BE/FE/DBE) |
| 10 | Debugging | VS Code + سجلات JSON (BE-013) |
| 11 | Logging | LDW-008 (المصادر الستة) + docker logs |
| 12 | Troubleshooting | DBE-017 (التشخيص الخمسي) + LDW-009 |
| 13 | Safe Shutdown | LDW-010 (docker-down الآمن) |
| 14 | Data Backup and Restore | DBE-012/013 (pg_dump/pg_restore) |

### 2) الهدف الحرفي

الدليل الموحد يغني عن الشفهي — والجسد الحالي (قرابة مئة وثيقة معتمدة/معلنة بالسلاسل) يغطي الأربعة عشر نمطياً — ودليل الانضمام المبسط (onboarding موحد يربط كل بند بمرجعه) يصدر بقرار ADR-11195 — **"دون الاعتماد على تعليمات شفهية غير موثقة"** قيد دائم.

### 3) الحدود

بلا وثائق onboarding جديدة منفصلة الآن (§24: تعديل Repository محظور — والأدلة أعلاه مرجعية قائمة) — التحديث والدك التوثيقي بقرار معتمد بعد البوابة.

## الاعتماديات

[local-development-workflow.md](local-development-workflow.md) · [../workstation/operating-system-architecture.md](../workstation/operating-system-architecture.md) · [../database/database-readiness-report.md](../database/database-readiness-report.md) · قرار ADR-11195.

## معايير القبول

AC-16 (توثيق Developer Onboarding) — الأربعة عشر بالمراجع والهدف الحرفي.

## المراجع

- [../../../../README.md](../../../../README.md) — بوابة المشروع · [developer-command-architecture.md](developer-command-architecture.md) — LDW-002.
