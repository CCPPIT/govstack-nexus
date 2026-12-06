# ADR-111108: استراتيجية فحص الأسرار (Secret Scanning Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111108 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) — **حالة §16 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## السياق (Context)

§8.4 المنع الست (API Keys · Database Credentials · Private Keys · Access Tokens · Cloud Credentials · Signing Secrets) والمرشحون الثلاثة (Gitleaks · detect-secrets · GitHub Secret Scanning بحسب الخطة والتوفر) والقاعدة الأمنية: **"لا يجوز تخزين أسرار حقيقية داخل Git Repository أو ملفات الأمثلة أو Test Fixtures"** — والجسد: placeholders حصراً (CFG-006: "لا أسرار حقيقية هنا أبداً") + فاحصات المراحل تفحص الأنماط الضارة + .gitignore/.dockerignore — و§20: تثبيت Git Hooks محظور.

## بيان المشكلة (Problem)

أي استراتيجية فحص أسرار تُعتمد فوق الجسد؟

## محددات القرار (Decision Drivers)

القاعدة الأمنية المطلقة · المنع الست · Secret Exposure (§19) · سلاسل الأسرار السلفية (BE-010 → 11182 → 11204 → CFG-006) · §20.

## البدائل (Options)

1. **Gitleaks الآن (CI + خطاف)** — مرفوض: §20 (تثبيت Git Hooks وتشغيل Scans محظور) — بقرار بعد البوابة.
2. **الاعتماد على اليقظة البشرية** — مرفوض: Secret Exposure (§19) — التسريب لا يراجع بنفسه.
3. **تساهل مع Test Fixtures** — مرفوض: القاعدة حرفية ("أو ملفات الأمثلة أو Test Fixtures") — صفر استثناءات.

## القرار المقترح (Proposed Decision)

استراتيجية **المنع-المزدوج**: الوقاية القائمة (placeholders + .gitignore/.dockerignore + قاعدة Fixtures المطلقة) معتمدة نمطاً — والكشف الآلي (من Gitleaks/detect-secrets/GitHub بعد تقييم فعلي) بقرار معتمد يفعّل QG-07 — والنتائج تمر الحوكمة (§10.3) — وأي سر مكشوف يمر Rotation Procedure (CFG-006 السلفي — الدورة السباعية) — التفصيل: [CQ-006](../engineering/development-environment/quality/security-scanning-strategy.md).

## العواقب (Consequences)

إيجابية: القاعدة الأمنية موحدة عبر خمس سلاسل أسرار — الكشف جاهز بالقرار. سلبية: بلا أداة كشف الآن — الفاحصات النمطية تحل جزئياً.

## المخاطر (Risks)

Secret Exposure (§19) — "Secret Scanning + Rotation Procedure" تعالج حرفياً.

## الأثر الأمني (Security Impact)

القاعدة الأمنية هي القرار — مطلقة بلا استثناءات.

## الأثر التشغيلي (Operational Impact)

pre-commit القائم يستقبل الخطاف بقرار — بلا عبء الآن.

## الأثر على الاختبار (Testing Impact)

Test Fixtures نظيفة (synthetic حصراً — BE سلفاً) — الفحص الآلي مستمر.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [CQ-006](../engineering/development-environment/quality/security-scanning-strategy.md).
