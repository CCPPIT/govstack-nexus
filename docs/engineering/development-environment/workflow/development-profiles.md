# ملامح التطوير — Development Profile Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | ملامح التطوير (LDW-003 — الخرج LDW-D03 · §5) |
| **معرف الوثيقة** | MVB-PH11.1.8-LDW-003 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.8 — ضمن 11.1 |

## الغرض

توثيق الملامح الثلاثة (§5) — بالهامش الحاكم: **"وجود PostgreSQL في كل Profile لا يفرض تشغيله داخل Docker؛ يمكن أن يكون خدمة محلية مستقلة وفق قرار Phase 11.1.5"** — بمحاذاة سلاسل 11.1.6/11.1.7.

## النطاق

الملامح الثلاثة · المقارنة · الالتقاء.

## التفاصيل التقنية

### 1) الملامح الثلاثة (§5.1..5.3 حرفياً)

**Minimal Development Profile** (Next.js Frontend · Django Backend · PostgreSQL أو قاعدة بيانات محلية معتمدة) · **Standard Development Profile** (Minimal + Mailpit + API Mocking عند الحاجة) · **Extended Development Profile** (Standard + Redis · Celery Worker · MinIO).

### 2) المقارنة (§5.4 — بالحالة الحرفية)

| Feature | Minimal | Standard | Extended | الجسد |
|---|---|---|---|---|
| Frontend | Yes | Yes | Yes | nexus-web معلنة |
| Backend | Yes | Yes | Yes | nexus-backend معلنة |
| PostgreSQL | Yes* | Yes* | Yes* | **النجمة الحاكمة**: لا يفرض Docker — قرار 11.1.5 (DBE-003 PENDING) |
| Mailpit | No | Yes | Yes | غائبة — SHOULD (ADR-1422) |
| Redis | No | Optional | Yes | معلنة — Conditional (ADR-1418) |
| Celery | No | Optional | Yes | معلن — Conditional (ADR-1420) |
| MinIO | No | Optional | Yes | غائبة — CONDITIONAL (ADR-1423) |

### 3) الالتقاء بالسلاسل

11.1.6 (LS-016 — "البدء بتقييم Profile A" والملامح الثلاثة) · 11.1.7 (§6.3 — core/standard/extended و"لا يعني وجود Profile أن الخدمات المرتبطة به أصبحت متطلبات أساسية") — هذا القرار (ADR-11187 — Proposed) يوحّد التسمية الثلاثية عبر المراحل دون تحويل أي حالة سلف (Conditional يبقى Conditional).

### 4) الحدود

بلا ملفات profiles ولا تعديل compose (§24) — الملامح نموذج اعتماد مستقبلي: تشغيل Minimal ممكن اليوم بأمر الخدمات الانتقائي (`docker compose up postgres backend web` — dev-up.ps1 يشغّل الخدمتين أساساً حرفياً) — والملف المعتمد يُوثق بأمر موحد (dev:start — القرار).

## الاعتماديات

[developer-command-architecture.md](developer-command-architecture.md) · [../local-services/development-profiles.md](../local-services/development-profiles.md) — LS-016 · [../containers/compose-design.md](../containers/compose-design.md) — CON-003.

## معايير القبول

AC-03 (تحديد Development Profiles) — الثلاثة بالنجمة والالتقاء.

## المراجع

- [../database/hosting-strategy.md](../database/hosting-strategy.md) — DBE-003 · [../local-services/service-inventory.md](../local-services/service-inventory.md) — LS-002.
