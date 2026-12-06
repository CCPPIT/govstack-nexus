# استراتيجية تهيئة VS Code (VS Code Configuration Strategy)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | استراتيجية تهيئة VS Code وحوكمة الإضافات |
| **معرف الوثيقة** | MVB-PH11.1.2-WSA-005 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

معمارية VS Code (§7): المسؤوليات العشر وفئات الإضافات الحادي عشر وتهيئة مساحة العمل والقواعد الأمنية الست — **"هذه قائمة مرشحة. يجب مراجعة ناشري الإضافات وصلاحياتها وصيانتها قبل اعتمادها"** (حرفياً) — **"لا تتم كتابة هذه الملفات أو تعديلها في هذه المرحلة"** (§7.3 حرفياً).

## النطاق

التصميم الكامل لتهيئة VS Code — **بلا إنشاء .vscode/ أو تثبيت إضافة** (§23 حرفياً — والفعلي: .vscode غائب بالمستودع ويتجمّد غائباً).

## التفاصيل التقنية

### مسؤوليات VS Code (§7.1 حرفياً — عشر)

TypeScript Development · React Development · Next.js Development · Python Development · Django Development · Git Integration · Debugging · Testing · Markdown Documentation · Terminal Integration.

### فئات الإضافات المرشحة (§7.2 حرفياً — أحد عشر)

| الإضافة | الغرض الحرفي | مراسلها الفعلي بالمستودع |
|---|---|---|
| Python | Python Language Support | apps/backend (pyproject) |
| Pylance | Python Intelligence | — |
| Django Support | Template and Development Assistance | apps/backend |
| ESLint | JavaScript/TypeScript Linting | eslint.config.mjs + packages/eslint-config |
| Prettier | Code Formatting | .prettierrc.json + format:check حي |
| Tailwind CSS | CSS Intelligence | apps/web (Tailwind مثبت) |
| GitLens | Git History and Insights | — |
| Docker | Container Management | compose القائم |
| YAML | YAML Validation | ci.yml + compose |
| EditorConfig | Consistent Formatting | .editorconfig قائم فعلاً |
| Playwright | E2E Test Assistance | مرشح غير معتمد (فجوة E2E — DERS-004) |

### هيكل تهيئة مساحة العمل (§7.3 حرفياً — مقترح غير منشأ)

```text
.vscode/
├── settings.json      # إعدادات مساحة العمل المشتركة
├── extensions.json    # التوصيات الخاصة بالإضافات
├── launch.json        # إعدادات Debugging
└── tasks.json         # المهام المتكررة
```

**"لا تتم كتابة هذه الملفات أو تعديلها في هذه المرحلة"** — والتحقق الفعلي: `.vscode` غائب بالمستودع ويتجمّد غائباً (محقق المرحلة) — إنشاؤه لاحقاً بقرار معتمد وموافقة مستقلة.

### القواعد الأمنية الست (§7.4 حرفياً)

1. مراجعة Extensions قبل التثبيت.
2. تجنب الإضافات مجهولة المصدر.
3. **عدم وضع Secrets في Workspace Settings.**
4. عدم مشاركة مسارات أو إعدادات شخصية حساسة.
5. تجنب تشغيل أوامر غير موثوقة تلقائياً.
6. مراجعة إعدادات Workspace Trust.

## الاعتماديات

[ADR-11125 المحرر الأساسي](../../../decisions/ADR-11125-vscode-primary-editor.md) · [ADR-11126 حوكمة الإضافات](../../../decisions/ADR-11126-vscode-extension-governance.md) · [DERS-013 الأمن](../requirements/security-requirements.md).

## معايير القبول

- **AC-05**: تحديد VS Code Strategy — المسؤوليات والتهيئة والقواعد الست أعلاه.
- **AC-06**: تحديد Extension Governance — الفئات الحادية عشرة المرشحة + بوابة مراجعة الناشرين والصلاحيات والصيانة حرفياً.

## المراجع

1. [مواصفة المحطة WSA-001](workstation-architecture-specification.md).
2. [خط الأساس الأمني WSA-013](workstation-security-baseline.md) (Extensions Trusted Sources).
