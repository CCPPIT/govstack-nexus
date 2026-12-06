# توثيق DevOps (DevOps Documentation)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | توثيق DevOps — الهيكل المستهدف وخريطة التسليمات |
| **معرف الوثيقة** | MVB-PH11-DEV-018 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11 |

## الغرض

توثيق إعداد المطور — **"هذا هيكل توثيقي مستهدف وليس أمراً بإنشاء جميع الملفات الآن"** (حرفياً §19) — بخريطة الهيكل المستهدف إلى التسليمات الفعلية.

## النطاق

**الهيكل المستهدف حرفياً §19 (15 ملفاً تحت docs/engineering/devops/):** development-environment · workstation-setup · runtime-versions · dependency-management · environment-configuration · local-development-workflow · docker-strategy · testing-environment · code-quality · git-workflow · ci-architecture · cicd-strategy · secrets-management · observability · troubleshooting — **الخريطة**: التسليمات العشرون (DEV-DEL-001..020) بهذا المجلد تغطي الملفات الخمسة عشر (environment-architecture/workstation/specs تدمج أدوار workstation-setup وgit-workflow وtroubleshooting عبر [DEV-002](workstation-specification.md) و[DEV-011](git-hooks-commit-standards.md) و[DEV-020](environment-readiness-report.md)) — **الأدلة الفعلية**: README (المتطلبات والبدء السريع وفحوص التحقق) هو توثيق الإعداد القائم الفعلي — troubleshooting يوثق بمحلاته الموجودة (فحص setup-dev · /api/health · سجلات).

## التفاصيل التقنية

**قاعدة التوثيق الحاكمة:** مصدر الحقيقة للأوامر هو [README](../../../README.md) والسكربتات الثلاثة الفعلية — أي وثيقة توصف أمراً تعتمده من تلك المصادر الحية ولا تخترع أوامر ("لا نفترض أن جميع الأوامر موجودة" — §8 حرفياً) — الملفات المستهدفة غير المنشأة تنشأ بأدوارها عند الحاجة المعتمدة ولا تنشأ استباقياً — كل تحديث توثيقي يمر بحوكمة §20 (مبرر · مراجعة · ADR عند قرار أدوات) ويحدَّث مع كل تغيير أدوات فعلية.

## الاعتماديات

[README](../../../README.md) — التوثيق القائم · [DEV-019](adr-register.md) — القرارات · [ADR-1120](../../decisions/ADR-1120-developer-documentation.md) · D-43.

## معايير القبول

- AC-18: إعداد المطور موثق (الهيكل المستهدف + الخريطة + README القائم).
- الحالة: Proposed — Pending Approval (بوابة §26).

## المراجع

MVB-PH11 §19 · README · D-43.
