# فصل بيئات التشغيل — Development/Test/Production Separation

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | فصل البيئات (CON-011 — الخرج CON-D11 · §11) |
| **معرف الوثيقة** | MVB-PH11.1.7-CON-011 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## الغرض

توثيق فصل البيئات الأربع (§11) — والحرفية: **"يجب عدم استخدام إعداد واحد لجميع البيئات"** و**"Production Containerization ليست ضمن تنفيذ هذه المرحلة"** — بجسد فصل قائم حاسم.

## النطاق

البيئات الأربع · متطلبات كل منها · الجسد الحاسم.

## التفاصيل التقنية

### 1) البيئات الأربع (§11 — بالخصائص الحرفية)

| Environment | Characteristics | الجسد |
|---|---|---|
| Development | Hot Reload, Bind Mounts, Debugging | CMDs الحية: runserver + `pnpm dev` (تعليقا Dockerfiles الحرفيان) |
| Testing | Isolated Test Services, Reproducible Execution | **فصل حاسم**: :memory: + EAGER بلا حاويات (testing.py — 11.1.5/11.1.6) |
| Staging | Production-Like Configuration | settings/staging.py + قالب بيئة — بلا حاويات |
| Production | Minimal Images, Secure Runtime, Controlled Deployment | settings/production.py إلزامي — **بلا تنفيذ حاويات** (الحرفية) |

### 2) متطلبات التطوير (§11.1)

دعم Hot Reload (القائم — dev CMDs) · سهولة الوصول إلى Logs (docker logs + JSON) · Bind Mounts عند الحاجة (تقييم CON-007) · بيانات اختبار غير حساسة.

### 3) متطلبات الاختبار (§11.2)

قواعد بيانات مستقلة (**منفذ جذرياً** — :memory: لا PostgreSQL اختباري) · بيانات اختبار مؤقتة · عدم استخدام Production Secrets (testing.py بلا اعتماد [مطلوب]) · تشغيل Unit وIntegration Tests (pytest — 22 حية) — والاستمرارية: **"تشغيل Unit وIntegration Tests"** ضمن بيئة الاختبار المستقلة لا الحاويات.

### 4) متطلبات الإنتاج (§11.3) — بلا تنفيذ

Production Images فقط · عدم تشغيل Debug Mode · Non-Root Containers · Secret Management · Health Checks · Logging · Image Scanning · Backup and Recovery Strategy · Deployment Security Review — والحرفية الحاكمة: **"Production Containerization ليست ضمن تنفيذ هذه المرحلة"** — معايير مستقبلية بقرار نشر معتمد (ADR-11174/11183 + سياسة Release).

## الاعتماديات

[environment-configuration-strategy.md](environment-configuration-strategy.md) · [compose-design.md](compose-design.md) · [../database/environment-isolation-specification.md](../database/environment-isolation-specification.md) — DBE-005.

## معايير القبول

AC-12 (الفصل بين بيئات التشغيل) — الأربع بالخصائص والحرفيتان.

## المراجع

- [../database/testing-specification.md](../database/testing-specification.md) — DBE-014 · [../local-services/testing-specification.md](../local-services/testing-specification.md) — LS-017.
