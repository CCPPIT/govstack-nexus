# سياسة أمان الأنواع — Type Safety Policy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | أمان الأنواع (CQ-005 — الخرج D-111105 · §6.4 و§7.3) |
| **معرف الوثيقة** | MVB-PH11.1.11-CQ-005 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## الغرض

توثيق سياسة Type Safety بالنظامين (§6.4 TypeScript و§7.3 Python) — بالحرفيتين: **"يجب تقييم التوافق مع المكتبات الحالية وعبء ترحيل الكود قبل فرض جميع الخيارات"** و**"لا يتم اعتماد الأداة النهائية قبل تجربة ممثلة على الكود الفعلي"** — بجرد فعلي للخيارات المفعلة والفجوة.

## النطاق

خيارات TS الثمانية · مقارنة mypy/Pyright · محددات الاختيار · الفجوة.

## التفاصيل التقنية

### 1) TypeScript Strictness (§6.4 — الجرد الفعلي)

"يوصى بتقييم تفعيل TypeScript Strict Mode" — والجرد الفعلي (packages/typescript-config/base.json — مستهلكة بapps/web): **strict: true** (يشمل noImplicitAny وstrictNullChecks ضمن المجموعة) · **noUncheckedIndexedAccess: true** · **noUnusedLocals: true** · **noUnusedParameters: true** · **noFallthroughCasesInSwitch: true** — **5 من 8 خيارات مفعلة فعلاً** (strict وnoImplicitAny وstrictNullChecks عبر strict + الثلاثة المنفردة) — و**exactOptionalPropertyTypes غير مفعلة** — والحرفية: **"يجب تقييم التوافق مع المكتبات الحالية وعبء ترحيل الكود قبل فرض جميع الخيارات"** — تقييم exactOptionalPropertyTypes معلق بقرار ADR-111104 — وtypecheck عبر turbo scripts قائم ("typecheck": "turbo run typecheck") — والCI لا يشغله بعد (فجوة خط — بقرار ADR-111111 و§20).

### 2) مقارنة mypy وPyright (§7.3 — الحرفية)

الغرضان متطابقان (Python Static Typing) · الاندماج: mypy "Requires suitable configuration/plugins where needed" وPyright "Requires suitable configuration and stubs" · **Selection: Evaluate — Evaluate** (الاثنان للتقييم) — ومحددات القرار السبعة: Django compatibility · Third-party type stubs · Existing codebase · Developer experience · CI execution time · False-positive rate · Maintainability — والحرفية الحاكمة: **"لا يتم اعتماد الأداة النهائية قبل تجربة ممثلة على الكود الفعلي"** — والجرد الفعلي: **صفر أدوات فحص أنواع Python مثبتة** (dev trio فقط — بلا mypy/Pyright — §20: تثبيتهما محظور) — التجربة الممثلة (عينة modules) بعد البوابة بقرار ADR-111106 — والحكم الرسمي: **Toolchain Selection: PENDING EVALUATION** (§22 حرفياً).

### 3) الوضع الحالي للأنواع بالجسد

TypeScript: مفروض فعلاً (strict + البناء tsc عبر turbo — وبلا any الضمني — noPropertyAccessFromIndexSignature موثقة بapi-client سلفاً) · Python: التعليق الإلزامي والإدخالات النوعية بالبنية (list[str] · annotations القائمة) دون مدقق آلي — الفجوة موثقة بقرارها (ADR-111106 — "Requires suitable configuration" بالحرفية).

### 4) الاستراتيجية المستهدفة

TS الخمسة المفعلة معيار ثابت — وexactOptionalPropertyTypes بتقييم عبء الترحيل قبل أي فرض — وPython: أداة واحدة (لا تشغيل أدوات متعددة لنفس الوظيفة دون مبرر — §7.1 حرفياً) بعد التجربة الممثلة — والأولوية: Domain وApplication (Business Risk — §12.2 سلفاً).

## الاعتماديات

[static-analysis-strategy.md](static-analysis-strategy.md) — CQ-004 · [tool-evaluation-report.md](tool-evaluation-report.md) — CQ-011 · قرارات ADR-111104/111106.

## معايير القبول

AC-06 (تحديد TypeScript Strictness Approach) — الخمسة المفعلة والثلاثية عبر strict والفجوة · AC-08 (تقييم mypy وPyright) — المقارنة والمحددات السبعة والحرفية.

## المراجع

- [../../../../packages/typescript-config/base.json](../../../../packages/typescript-config/base.json) — الخيارات الحية · [../backend/python-runtime-specification.md](../backend/python-runtime-specification.md) — BE · قرارات ADR-111104/111106.
