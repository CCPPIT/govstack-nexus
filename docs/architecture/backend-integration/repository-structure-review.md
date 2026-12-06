# مراجعة بنية مستودع الباك إند (Backend Repository Structure Review)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مراجعة بنية المستودع — توفيق الشجرة المستهدفة |
| **معرف الوثيقة** | MVB-PH10.8-BIR-018 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §23) |
| **المالك** | فريق معمارية GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH10.8 |

## الغرض

توفيق الشجرة المقترحة §15 مع الفعلي — **"هذه معمارية مستهدفة لا أمر بإنشاء كل مجلد"** و**"لا وحدات فارغة"** و**"لا نماذج ORM قبل اعتماد متطلبات الاستمرارية"** و**"لا تكرار مكونات مشتركة دون قرار ملكية"** (حرفياً §15 Important).

## النطاق

**التوفيق (فحص فعلي للمستودع):**

| عنصر §15 | الفعلي | الحكم |
|---|---|---|
| config/settings/{base,development,testing,production}.py + urls/asgi/wsgi | كامل (+__init__.py خامس + celery.py إضافة معتمدة 10.4) | متطابق + إضافة |
| modules/ (11 بالشجرة) | **16 حزمة**: 11 + sandbox/deployments/notifications (ب§4.1) + country_profiles/software_products (خارج الجرد الحرفي) | توفيق BIR-002 — identity_access منفذة (44 ملفاً) والبقية هيكلية 10.1 |
| shared/{domain,application,infrastructure,presentation,utilities} | domain ✓ infrastructure ✓ presentation ✓ utilities ✓ + **api/ وexceptions/ إضافات معتمدة** · application غائبة | متطابق بإضافات — application عند أول حاجة مشتركة |
| integrations/{govstack,external_providers} | غائبة | مؤجلة (D-38 — لا محولات الآن) |
| workers/{configuration,tasks,monitoring} | tasks ✓ (health_tasks.py) · configuration وmonitoring غائبتان | جزئي — عند أول نطاق مهام معتمد |
| tests/{unit,integration,contract,architecture,security,performance,acceptance} | unit ✓ architecture ✓ (ملفات فعالة: 22 اختباراً) + contract/integration/functional مجلدات معلنة فارغة | جزئي — security/performance/acceptance تنشأ بنطاقها (BIR-016) |
| scripts/ · manage.py · pyproject.toml · README.md | manage.py ✓ pyproject ✓ · scripts/ **بجذر المستودع** (نمط Monorepo) · لا backend/README.md | توفيق: scripts بالجذر معتمد؛ README.md عند أول وثيقة تشغيلية |

## التفاصيل التقنية

**قاعدة التقديم الحاكمة (حرفياً §15):** الموديولات تُقدم وفق النطاق المعتمد · **"لا وحدات فارغة"** تقيّد أي تقديم جديد (الحزم الهيكلية القائمة معتمدة من 10.1 وتوثق ب[BIR-002](architecture-reconciliation-report.md)) · **"لا نماذج ORM قبل اعتماد متطلبات الاستمرارية"** (نموذج وحيد قائم من 10.4) · **"لا تكرار مكونات مشتركة دون قرار ملكية"** (shared/ ملكية مركزية — المكرر يرفض) — **الاستنتاج**: الشجرة الفعلية متوافقة مع الشجرة المستهدفة بإضافات معتمدة سلفاً وفجوات مسجلة — صفر بنية جديدة أنشئت في هذه المرحلة (§22 — D-42).

## الاعتماديات

[BIR-002](architecture-reconciliation-report.md) · [BIR-003](backend-module-inventory.md) · [ADR-108-002](../../decisions/ADR-108-002-backend-module-ownership.md) · C-29.

## معايير القبول

- AC-19: بنية المستودع مراجعة (الجدول أعلاه — كل فروق §15 موفقة أو مسجلة).
- الحالة: Proposed — Pending Approval (بوابة §23).

## المراجع

MVB-PH10.8 §15 · C-29 · D-42.
