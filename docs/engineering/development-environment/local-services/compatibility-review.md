# مراجعة توافق الأدوات — Compatibility Review

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مراجعة التوافق (LS-019 — Tool Compatibility) |
| **معرف الوثيقة** | MVB-PH11.1.6-LS-019 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## الغرض

توحيد آلية التقييم لأدوات الخدمات المرشحة قبل أي اعتماد — **دون أي تثبيت الآن** (§24) — بمحاذاة خطط التدقيق الموحدة السابقة (BE-019 · DBE-019).

## النطاق

نطاق التقييم · معايير المواءمة · المحفزات · آلية التوثيق.

## التفاصيل التقنية

### 1) نطاق التقييم (الأدوات المرشحة الخمس)

| الأداة | الغرض | المرجع الحرفي | القرار المعلق |
|---|---|---|---|
| Mailpit | Local Email Capture | "المرشح الأول للتقييم، وليس أداة معتمدة نهائياً" (§8.2) | ADR-1422 |
| MinIO | S3-Compatible Storage | خيار ب§9.2 — غائب | ADR-1423 |
| WireMock / MockServer / Prism | API Mocking | "حسب نوع التكامل، وليس تثبيت جميع الأدوات" (§10.3) | ADR-1424 |
| Flower / Prometheus / Grafana | Local Observability | README monitoring الحرفي + تأجيل §16 | ADR-1431 |
| Redis / Celery | خدمتان معلنتان | Conditional حرفياً (§5.5/§6.5) | ADR-1418/1420 |

### 2) معايير المواءمة الموحدة (مطابقة §4.2 المرحلة 10 والدروس السابقة)

Compatibility · Security · Maintenance · Reliability · Developer Experience · **Windows Support** · Documentation Quality · Operational Complexity · Cost of Ownership + الحرفية الحاكمة لهذه المرحلة: **"لا نضيف أي Local Service إلا إذا كانت هناك حاجة وظيفية أو هندسية واضحة تبرر وجودها"** — الحاجة تسبق الأداة.

### 3) المحفزات

أول Use Case فعلي لكل خدمة (بريد · ملفات · تكامل · دوري) · قرار ملامح التطوير (ADR-1434) · مراجعة 11.1.7 (Containerization — المرجع الحرفي لcompose) — والمحفز الجاري: بوابة §25 ثم 11.1.7.

### 4) آلية التوثيق

كل تقييم يصدر قراره بسلسلة المستودع (ADR-1417..1436) بحالة "Proposed — Pending Approval" حتى اعتماده — والأدلة ترفق — **"لا تثبيت"** أثناء التقييم (قيود §24).

## الاعتماديات

[email-testing-specification.md](email-testing-specification.md) · [object-storage-specification.md](object-storage-specification.md) · [api-mocking-specification.md](api-mocking-specification.md) · [observability-specification.md](observability-specification.md) · قراري ADR-1422/1424.

## معايير القبول

AC-05/AC-06/AC-07/AC-08 (الاستراتيجيات مقيَّمة) — المراجعة توحد آلية الحسم.

## المراجع

- [../database/compatibility-audit-plan.md](../database/compatibility-audit-plan.md) — DBE-019 (الأم النمطية) · [../backend/compatibility-audit-plan.md](../backend/compatibility-audit-plan.md) — BE-019.
