# ADR-11128: استراتيجية Git على المحطة (Git Workstation Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11128 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 |

## السياق (Context)

§9 الدعم التسعة والقواعد الأمنية الخمس — القائم: REP-010 (init-git.ps1) · خطافات pre-commit · .gitignore شامل · Tagging مرشح وRemote Authentication بلا Credentials منشأة (§23).

## بيان المشكلة (Problem)

كيف توفر دورة Git كاملة (clone→tag) بأمن مصادقة موثوق دون إنشاء بيانات اعتماد الآن؟

## محددات القرار (Decision Drivers)

"SSH أو HTTPS وفق سياسة المصادقة المعتمدة" (حرفياً — السياسة بتقرير مستقبلي) · "عدم حفظ Tokens في ملفات المشروع" · §23 (Creating Git Credentials محظور) · DER-016 الثمانية.

## البدائل (Alternatives)

1. **إنشاء SSH keys/Tokens الآن** — مرفوض: §23 حرفياً.
2. **HTTPS بتخزين Token بالنص** — مرفوض: يخالف القاعدة الثانية صراحة.
3. **التأخير بلا مسار** — مرفوض: init-git.ps1 مسار تهيئة حي قائم.

## القرار المقترح (Proposed Decision)

دورة Git كاملة **بالتصميم** (الدعم التسعة) — المصادقة وفق سياسة معتمدة مستقبلاً (SSH أو HTTPS) عبر init-git.ps1 (REP-010) — التحقق من هوية Commit عند الحاجة — Tagging بقرار إصدار معتمد — التفصيل: [WSA-007](../engineering/development-environment/workstation/git-workstation-strategy.md).

## العواقب (Consequences)

إيجابية: مسار تهيئة حي جاهز (REP-010). سلبية: بلا مصادقة فعلية الآن — التتبع عبر السجلات.

## المخاطر (Risks)

Token متسرب أو هوية مزورة — القواعد الخمس والفحص الآلي تعالجان.

## الأثر الأمني (Security Impact)

No Secret Commits + مراجعة .gitignore دورية + هوية Commit عند الحاجة — حرفياً §9.

## الأثر التشغيلي (Operational Impact)

السير الموحد (DEA-010) يغطي clone/branch/commit/PR — Tagging يضاف بقراره.

## الأثر على الاختبار (Testing Impact)

لا أثر مباشر — CI يتكامل بالـPR (خطوة 13).

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [WSA-007](../engineering/development-environment/workstation/git-workstation-strategy.md).
