# سياسة أولوية التكوين — Configuration Precedence Policy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سياسة الأولوية (CFG-009 — الخرج CFG-D09 · §12) |
| **معرف الوثيقة** | MVB-PH11.1.9-CFG-009 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## الغرض

توثيق أولوية مصادر الإعدادات (§12) — بالحرفيتين الحاكمتين: الأولوية الفعلية "محددة لكل Framework ومصدر إعدادات، وألا تُفترض قاعدة عامة تتعارض مع سلوك Next.js أو Django أو Docker" و"تجنب وجود مصادر متعددة لنفس القيمة دون سياسة واضحة".

## النطاق

التدرج التصميمي · القاعدة لكل إطار · الجسد.

## التفاصيل التقنية

### 1) التدرج التصميمي (§12 — الحرفي)

Approved Runtime Configuration → Environment-Specific Values → Application Defaults — الأعلى: المعتمد وقت التشغيل، ثم القيم الخاصة بالبيئة، أخيراً الافتراضيات — **"مثال تصميمي"** (الحرفية) لا قاعدة مطلقة.

### 2) القاعدة لكل إطار (الحرفية الحاكمة)

**"يجب أن تكون الأولوية الفعلية محددة لكل Framework ومصدر إعدادات، وألا تُفترض قاعدة عامة تتعارض مع سلوك Next.js أو Django أو Docker"** — والفعلية الموثقة بالجسد: Django (os.environ فوق base defaults — DJANGO_SETTINGS_MODULE يحدد الوحدة · os.environ.get بقيم افتراضية بالتطوير ورفض بالإنتاج) · Next.js (process.env بوقت البناء للتشهيلية — NEXT_PUBLIC_ inline بالbundle — قاعدة إطار حرفية) · Docker Compose (environment/compose يتفوق على قيم الصورة الافتراضية — env_file يمرر للتشغيل) — ثلاث قواعد إطارية موثقة لا قاعدة عامة.

### 3) منع التعدد دون سياسة

**"تجنب وجود مصادر متعددة لنفس القيمة دون سياسة واضحة"** — والجسد المنفذ: كل قيمة بمصدر واحد معلن (POSTGRES_HOST: env القالب → تجاوز compose للحاويات بسياسة معلنة "داخل شبكة Compose: اسم خدمة القاعدة" — تعليق حرفي) — وDJANGO_SETTINGS_MODULE محدد بوضوح — والسجل (CFG-005) يمنع التكرار (المعيار 4: عدم تكرار الأسماء لمعانٍ مختلفة).

### 4) الاستراتيجية المستهدفة

التدرج التصميمي مرجع عام — والقاعدة الفعلية لكل إطار توثق عند أول تعارض بقرار ADR-11205 — ولا مصدر ثالث جديد (Secrets Runtime) إلا بقرار التكامل (CFG-006).

## الاعتماديات

[configuration-loading-specification.md](configuration-loading-specification.md) — CFG-007 · [environment-variables-registry.md](environment-variables-registry.md) — CFG-005 · قرار ADR-11205.

## معايير القبول

AC-10 (تحديد Configuration Precedence) — التدرج والقاعدة لكل إطار والمنع.

## المراجع

- [../../../infrastructure/docker/docker-compose.yml](../../../../infrastructure/docker/docker-compose.yml) — التجاوزات المعلنة · [../frontend/environment-variables-policy.md](../frontend/environment-variables-policy.md) — FE-011.
