# تقرير تقييم أدوات المحاكاة — Tool Evaluation Report

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تقييم الأدوات (D-111318 — §9.2 و§13.2 و§15.2) |
| **معرف الوثيقة** | MVB-PH11.1.13-D-111318 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## الغرض

توثيق تقييم أدوات بيانات الاختبار والخدمات المحاكية — **Tool Selection: PENDING EVALUATION** — والحرفية السلفية الحاكمة: **"يجب ألا نضيف أداة لمجرد أنها مشهورة؛ بل يجب أن يكون لها دور محدد في منظومة الاختبار"** — بجرد فعلي.

## النطاق

الجرد المزدوج (بيانات · محاكاة) · المعايير · التوافق.

## التفاصيل التقنية

### 1) الجرد المزدوج (فحص آلي — صفر مثبت من منظومة المحاكاة)

| الفئة | المرشحون | الجرد |
|---|---|---|
| توليد البيانات | Faker (Seed ثابت — تعليمي حصراً) · Factory Boy | **غير مثبتين** (dev trio مجمد) |
| Mock APIs | WireMock · MockServer · Prism · MSW · pytest-mock · respx · responses | **السبعة غير مثبتة** (§27: التثبيت محظور) |
| البريد المحلي | Mailpit · MailHog · Django Console Email Backend | **الثلاثة غير مثبتة** (Console Django قياسي — لا تثبيت) |
| التخزين | MinIO · Filesystem Fake · Temporary Local · Cloud Sandbox | **الأربعة غير مثبتة** |

— والحرفية الحاكمة: **"يجب اختيار الأدوات وفق طبيعة التكامل، وعدم استخدام Mock Server منفصل لكل خدمة دون مبرر"** — والاتساق: pytest-mock/respx/responses لمكتبات Python وMSW للواجهة وPrism مرجح نمطاً (OpenAPI-أولاً — قرار سلف ADR-111208) — والقرارات أداة-أداة بعد البوابة.

### 2) معايير التقييم (نمط §22.1 سلف D-111215 — العشرة)

Compatibility · Maintenance Status · License · Security · Developer Experience · CI Compatibility · Runtime Performance · Documentation Quality · Community Support · Integration Complexity — ومعيار Mock-to-Sandbox (الانتقال Configuration-controlled — ADR-111317) قيد اختيار إضافي.

### 3) التوافق (AC-19) وAC-21

التوافق مع القائم **بلا أي تعديل**: pytest-django (:memory: + EAGER) وvitest (×3 عبر turbo) وdev trio المجمد والcompose الوحيد المجمد (infrastructure/docker — §27: لا Docker Compose Files جديدة) — و**AC-21 (لا تعارض مع 11.1.12)**: التقاطعات موثقة (D-111207 بيانات · D-111208 عزل · D-111206 عقود · D-111209 أمن · D-111213 تقارير · D-111215 أدوات) — هذه المرحلة تبني فوقها ولا تعدلها (الفاحص يتحقق آلياً).

## الاعتماديات

[tool-evaluation-report.md](../tool-evaluation-report.md) — D-111215 السلفي · [mock-api-specification.md](mock-api-specification.md) — D-111307 · [../../../../../apps/backend/pyproject.toml](../../../../../apps/backend/pyproject.toml) — المثبت الحي · قرار ADR-111306.

## معايير القبول

AC-19 (تقييم توافق الأدوات) — الجرد المزدوج والمعايير · AC-21 (لا تعارض مع 11.1.12) — التوثيق أعلاه والفاحص.

## المراجع

- [adr-register.md](adr-register.md) — D-111319 · [phase-readiness-report.md](phase-readiness-report.md) — Tool Selection: PENDING EVALUATION (§29) · قرار ADR-111306.
