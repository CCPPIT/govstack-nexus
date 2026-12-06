# مواصفة أمن الخدمات المحلية — Security Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة الأمن (LS-013 — §15) |
| **معرف الوثيقة** | MVB-PH11.1.6-LS-013 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## الغرض

توثيق متطلبات الأمن العشرة (§15) — والحرفية الحاكمة: **"يجب عدم اعتبار أن الخدمة آمنة لمجرد أنها تعمل محلياً"** — دون تعديل تكوين (§24).

## النطاق

المتطلبات العشرة — بجرد فعلي يوثق الفجوات بصراحة.

## التفاصيل التقنية

### 1) المتطلبات العشرة — الحالة الفعلية

| المتطلب | القائم |
|---|---|
| Local-Only Exposure by Default | **فجوة موثقة**: المنافذ الأربعة مربوطة بكل الواجهات ("5432:5432" بلا بادئة 127.0.0.1) — الإصلاح الموجَّه (ربط localhost حصرياً) بقرار ADR-1429 مع 11.1.7 (Configuration Changes NOT AUTHORIZED الآن) — تخفيف Exposed Local Services (**Critical**) |
| Least Privilege | أدوار القاعدة مفردة (nexus_dev — DBE-007) + بلا صلاحيات زائدة معلنة |
| Credential Protection | .gitignore + صفر أسرار (فحص آلي) + env_file للحواف |
| Network Isolation | شبكة compose الداخلية — الخدمات بأسمائها — منفذ |
| Secure Container Configuration | صور رسمية (postgres/redis alpine) + بلا خيارات خطرة معلنة — المراجعة الكاملة بقرار 11.1.7 |
| No Public Service Exposure | بلا خدمة معروضة عامة — الفجوة الوحيدة الربط الواسع أعلاه |
| Secret-Free Logs | حقول السجل الأربعة المحدودة (BE-013) — منفذ |
| Dependency Security | النطاقات المعلنة (pyproject) + فحص الثغرات معلق بقرار (فجوة CI المسجلة) |
| Safe Test Data | بيانات اصطناعية (:memory: + كائنات برمجية — DBE-014) — منفذ |
| Controlled File Access | بلا تخزين ملفات منفذ — التصميم بقرار ADR-1423 |

### 2) قراءة الجرد

الإشارة الصريحة للفجوة (الربط الواسع) واجبة التوثيق: القائم يعمل كما هو (§24) — والقرار الجاهز (ADR-1429 — Proposed) يلتزم الربط المحلي الحصري بأول فرصة تعديل معتمدة (11.1.7) — والحرفية الحاكمة تمنع الاعتماد الأمني على "العمل المحلي".

### 3) الحدود

لا تعديل compose أو منافذ أو Firewall (§24 + §19 القاعدة: "لا يتم تغيير خدمات Windows أو المنافذ أو Firewall دون موافقة") — الأمن بلا تنفيذ الآن.

## الاعتماديات

[networking-specification.md](networking-specification.md) · [../backend/backend-security-specification.md](../backend/backend-security-specification.md) — BE-016 · قراري ADR-1429/1426.

## معايير القبول

AC-13 (متطلبات الأمن معرفة) — العشرة بالفجوة والقيد — تخفيف Exposed Local Services (**Critical**).

## المراجع

- [../backend/secrets-management-policy.md](../backend/secrets-management-policy.md) — BE-010 · [../database/security-specification.md](../database/security-specification.md) — DBE-015.
