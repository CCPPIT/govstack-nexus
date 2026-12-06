# معمارية إدارة التكوين — Configuration Management Architecture

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية التكوين (CFG-001 — الخرج CFG-D01 · §1..§4) |
| **معرف الوثيقة** | MVB-PH11.1.9-CFG-001 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## الغرض

توثيق معمارية إدارة التكوين الموحدة (§1..§4) — والمبدأ الأساسي الحاكم: **"Configuration is externalized, validated, environment-specific, and securely managed."** — والأسئلة الثمانية المؤسسة (أين تحفظ · كيف تحمل · كيف تتحقق · كيف تفصل · كيف تدار الأسرار · كيف يمنع التسريب · كيف تتغير بلا كود · كيف تدقق وتسترد) — بجرد فعلي للجسد القائم.

## النطاق

الأهداف الاثنا عشر · المفاهيم الثلاثة عشر · المعمارية العليا · الطبقات الخمس · الحالة الوضعية.

## التفاصيل التقنية

### 1) الأهداف (§2 — CFG-001..012 بالمعرفات الحرفية)

CFG-001 Centralized Configuration · CFG-002 Environment Separation · CFG-003 Secret Management · CFG-004 Configuration Validation · CFG-005 Runtime Configuration · CFG-006 Environment Consistency · CFG-007 Configuration Security · CFG-008 Change Management · CFG-009 Auditability · CFG-010 Developer Experience · CFG-011 Documentation · CFG-012 Deployment Readiness.

### 2) المفاهيم (§3 — الثلاثة عشر)

Configuration · Environment · Environment Variable · Secret · Configuration Provider · Configuration Loader · Configuration Schema · Validation · **Secret Rotation** (تدوير الأسرار) · **Configuration Drift** (انحراف الإعدادات عن الحالة المعتمدة) — مصطلحات النظام قبل تصميمه.

### 3) المعمارية العليا (§4.1)

**Configuration Sources** (Defaults · Environment Variables · Secret Store) → **Configuration Loader** → **Configuration Validator** → **Application Settings** → Frontend (Next.js) وBackend (Django/DRF) — **"هذا التصميم يوضح الفصل بين مصادر الإعدادات وبين منطق التطبيق"** — والجسد القائم يطبقه: .env.example (القالب) + env_file/compose (المتغيرات) + Secret Store مؤجل (قرار CFG-006) + settings ×4 (المحمّل والمدقق — production يرفض غياب [مطلوب] فعلاً).

### 4) طبقات التكوين (§4.2 — الخمس) والحرفية

| Layer | Responsibility | الجسد |
|---|---|---|
| Default Configuration | القيم الافتراضية الآمنة | defaults بbase.py + قيم القالب التوضيحية |
| Environment Configuration | القيم الخاصة بالبيئة | settings ×4 + قوالب بيئات ×3 |
| Runtime Configuration | القيم أثناء التشغيل | env_file + os.environ |
| Secret Configuration | الأسرار وبيانات الاعتماد | placeholders فقط — بلا أسرار حقيقية (فحص آلي) |
| Application Settings | الإعدادات النهائية المستهلكة | Django settings الموحدة |

والحرفية الحاكمة: **"يجب عدم وضع الأسرار ضمن Default Configuration"** — والجسد متسق: base.py بلا أسرار والقيم التجريبية placeholder ("change-me...") بقالب لا يرفع.

### 5) الحالة الوضعية (§24 الحرفية)

**Status: PROPOSED — PENDING APPROVAL** · **Implementation: NOT STARTED** · **Configuration Files: NOT AUTHORIZED** · **Secrets Management Setup: NOT AUTHORIZED** · **Environment Changes: NOT AUTHORIZED** · **Repository Inspection: REQUIRED — منجز** — وقيود §24 الاثنا عشر حصراً (بلا .env فعلية ولا أسرار حقيقية ولا Secret Store ولا تعديل settings ولا Next.js ولا compose ولا Flags Service ولا نشر — "كل ذلك يتطلب موافقة تنفيذ مستقلة").

## الاعتماديات

[backend-configuration-specification.md](backend-configuration-specification.md) — CFG-004 · [frontend-configuration-specification.md](frontend-configuration-specification.md) — CFG-003 · [environment-separation-specification.md](environment-separation-specification.md) — CFG-002.

## معايير القبول

AC-01 (توثيق Configuration Architecture) — المبدأ والمعمارية والطبقات الخمس بالحرفية.

## المراجع

- [configuration-security-checklist.md](configuration-security-checklist.md) — CFG-015 · [configuration-readiness-report.md](configuration-readiness-report.md) — CFG-016.
- [../workflow/environment-validation-design.md](../workflow/environment-validation-design.md) — LDW-004 (التقاطع).
