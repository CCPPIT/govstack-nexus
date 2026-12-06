# استراتيجية Git للمحطة (Git Workstation Strategy)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | استراتيجية Git على محطة العمل |
| **معرف الوثيقة** | MVB-PH11.1.2-WSA-007 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

معمارية Git على المحطة (§9): الدعم التسعة والقواعد الأمنية الخمس — **"عدم حفظ Tokens في ملفات المشروع"** و**"عدم إدراج .env أو ملفات الأسرار في Git"** (حرفياً).

## النطاق

التصميم — **بلا إنشاء Git Credentials** (§23 حرفياً) — والقائم: REP-010 (init-git.ps1) وخطافات pre-commit و.gitignore الشامل.

## التفاصيل التقنية

### الدعم المطلوب (§9 حرفياً — تسعة)

Git Installation · Repository Cloning · Branch Management · Commit Management · Pull Requests · Code Review · Conflict Resolution · Tagging · Remote Repository Authentication — والقائم: cloning/branches/commits/PRs بسير العمل الموثق (DEA-010 بخطواته الخمس عشرة) · **Tagging مرشح** (فجوة مسجلة — قرار إصدار مستقبلي) · **Remote Authentication** عبر init-git.ps1 بـ-RemoteUrl (REP-010) — بلا إنشاء Credentials في هذه المرحلة (§23).

### القواعد الأمنية الخمس (§9 حرفياً)

1. **Security استخدام SSH أو HTTPS وفق سياسة المصادقة المعتمدة** — والسياسة بتقرير مستقبلي معتمد؛ init-git.ps1 يدعم RemoteUrl HTTPS/SSH كما هو.
2. **عدم حفظ Tokens في ملفات المشروع** — والتحقق: صفر أسرار مدققاً آلياً + القاعدة الحاكمة "لا أسرار حقيقية هنا أبداً" بالقوالب.
3. **عدم إدراج .env أو ملفات الأسرار في Git** — .gitignore يغطي .env وصيغه (قائم).
4. **مراجعة .gitignore** — المراجعة الدورية ضمن خط الأساس الأمني؛ التعديل بقرار معتمد (§23: لا تعديل ملفات).
5. **التحقق من هوية Commit عند الحاجة** — Conventional Commits بعرف DEV-DEL-011 + توقيع الالتزامات مستقبلاً بقرار.

### الربط بالتحكم بالإصدارات

متطلبات DER-016 الثمانية (branching · PRs · protected main · merge validation) موثقة بـ[DERS-014](../requirements/ci-requirements.md) — و Protected Branches إعداد مستوى المستودع الفعلي متطلب تهيئة مسجل.

## الاعتماديات

[ADR-11128 استراتيجية Git](../../../decisions/ADR-11128-git-workstation-strategy.md) · [خطافات DEV-DEL-011](../../devops/git-hooks-commit-standards.md) · [تخزين المشروع WSA-014](filesystem-storage-strategy.md).

## معايير القبول

- **AC-08**: تحديد Git Requirements — الدعم التسعة والقواعد الخمس أعلاه.
- صفر Credentials منشأة — صفر تعديل .gitignore (§23 حرفياً).

## المراجع

1. [مواصفة المحطة WSA-001](workstation-architecture-specification.md).
2. [خط الأساس الأمني WSA-013](workstation-security-baseline.md) (No Secret Commits).
