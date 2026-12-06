# مواصفة فصل البيئات — Environment Separation Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | فصل البيئات (CFG-002 — الخرج CFG-D02 · §5) |
| **معرف الوثيقة** | MVB-PH11.1.9-CFG-002 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## الغرض

توثيق استراتيجية البيئات الرسمية (§5) — بالقاعدة الحرجة: **"يمنع استخدام Production Secrets أو Production Database داخل بيئة التطوير أو الاختبار"** — بجرد فعلي للفصل المنفذ.

## النطاق

البيئات الخمس · المتطلبات الستة لكل بيئة · الجسد والفجوة.

## التفاصيل التقنية

### 1) البيئات الخمس (§5.1 — بالخصائص الحرفية)

| Environment | Purpose | Characteristics | الجسد |
|---|---|---|---|
| Development | التطوير المحلي | Debugging وHot Reload | development.py (DEBUG=True — "متاحة محلياً فقط") + dev CMDs |
| Testing | الاختبارات | بيانات وخدمات معزولة | testing.py (:memory: + EAGER + DEBUG=False — "محاكاة سلوك الإنتاج") |
| CI | التكامل المستمر | تنفيذ الفحوصات تلقائياً | ci.yml (Quality + Unit + Layers — بلا أسرار) |
| Staging | ما قبل الإنتاج | محاكاة قريبة للإنتاج | **فجوة موثقة** — لا staging.py بالبنية الفعلية (CFG-004) |
| Production | الإنتاج | إعدادات آمنة ومقيدة | production.py (إلزامي [مطلوب] + DEBUG=False + ALLOWED_HOSTS من env) |

### 2) متطلبات كل بيئة (§5.2 — الستة)

Configuration مستقل (settings منفصلة — منفذ للثلاثة القائمة) · Database Connection مستقل (:memory: اختباراً · حاوية تطويراً — منفذ حرفياً بالفصل الحاسم) · Credentials مستقلة (placeholders لكل بيئة) · Logging Policy مناسبة (LOG_LEVEL/LOG_FORMAT بالقالب) · Security Policy مناسبة (matrix CFG-015) · External Service Endpoints مناسبة (EXTERNAL/AI مجموعات مستقلة).

### 3) القاعدة الحرجة (§5.2) والجسد

**"يمنع استخدام Production Secrets أو Production Database داخل بيئة التطوير أو الاختبار"** — والجسد يطبقها جذرياً: testing.py بلا PostgreSQL أصلاً (:memory:) وبلا اعتماد [مطلوب] · development placeholders فقط · production الأسرار وحدها حقيقية (بلا ملفات — §24) — ومبدأ base.py: "الأساس فارغ بأمان".

### 4) الاستراتيجية المستهدفة

الخماسية الإطار الرسمي — وstaging.py (الفجوة) يُنشأ بقرار معتمد (ADR-11199 — "يجب مراجعتها مع بنية Django الفعلية قبل إنشائها" — CFG-004) — ولا اختراق للفصل بأي إعادة استخدام أسرار (مبدأ BE-010 السلفي).

## الاعتماديات

[backend-configuration-specification.md](backend-configuration-specification.md) · [../containers/environment-separation.md](../containers/environment-separation.md) — CON-011 · [../database/environment-isolation-specification.md](../database/environment-isolation-specification.md) — DBE-005 · قرار ADR-11199.

## معايير القبول

AC-02 (تحديد البيئات التشغيلية) — الخمسة والستة والقاعدة الحرجة.

## المراجع

- [configuration-security-checklist.md](configuration-security-checklist.md) — CFG-015 (المصفوفة) · [../database/environment-isolation-specification.md](../database/environment-isolation-specification.md) — القوالب.
