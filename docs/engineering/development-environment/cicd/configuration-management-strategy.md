# استراتيجية إدارة الإعدادات للنشر — Configuration Management Strategy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | إدارة الإعدادات (D-111514 — §18) |
| **معرف الوثيقة** | MVB-PH11.1.15-D-111514 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## الغرض

توثيق الفصل بين إعدادات البناء والتشغيل والأسرار (§18) واكتشاف الانحراف (§18.3) — بجرد فعلي.

## النطاق

الفصل الثلاثي · المتطلبات الثمانية · الانحراف الخماسي.

## التفاصيل التقنية

### 1) الفصل الثلاثي (§18.1)

**Build-Time Configuration** (تؤثر على البناء) · **Runtime Configuration** (تؤثر على التشغيل) · **Secret Configuration** (الحساسة — إدارة آمنة) — **متسق حرفياً مع طبقات الإعدادات الخمس السلفية (CFG-001 — "عدم وضع الأسرار ضمن Default Configuration") وفصل Public/Server-Only (CFG-003)** — لا flip — والقوالب الحية نمطاً (.env.example ×3 بلا أسرار).

### 2) متطلبات الإعدادات (§18.2 — الثمانية)

Environment-Specific Values · Secure Secret Injection · Configuration Validation (**سلفاً**: قواعد التحقق العشر وسلوك الفشل الخمسي — CFG-008) · Required Variable Checks · Configuration Versioning · Change Audit · **"No Secrets in Git"** · **"No Production Values in Local Environment"** — **والحرفيتان الأخيرتان مطابقتان حرفياً لسلاسل السلف (الأسرار وفصل البيئات)** — والجسد: القوالب الثلاث حيّة (environments ×3 — سلف CFG-002).

### 3) انحراف الإعدادات (§18.3 — الخمسة) والحرفية

**"Configuration Drift يحدث عندما تختلف إعدادات البيئة الفعلية عن الإعدادات المعتمدة"** — وآلية اكتشاف: تغييرات غير موثقة · متغيرات مفقودة · إعدادات غير متوافقة · اختلافات بين Staging وProduction · تغييرات أمنية غير معتمدة — **متسقة حرفياً مع آليات الانحراف السلفية (CFG-013 — الخمسة — لا flip — هذه المرحلة تربطها بالبيئات الثلاث والنشر)**.

## الاعتماديات

[../configuration/configuration-architecture.md](../configuration/configuration-architecture.md) — CFG-001 السلفي · [../configuration/configuration-drift-detection.md](../configuration/configuration-drift-detection.md) — CFG-013 · قرار ADR-111516.

## معايير القبول

AC-17 (تحديد Configuration Management) — الثلاثي والثماني والانحراف بالجرد الحي.

## المراجع

- [../../../../../infrastructure/environments/](../../../../infrastructure/environments/) — الحي ×3 · [deployment-security.md](deployment-security.md) — الأسرار · قرار ADR-111516.
