# قائمة فحص أمن الحاويات — Container Security Checklist

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | قائمة الأمن (CON-009 — الخرج CON-D09 · §12) |
| **معرف الوثيقة** | MVB-PH11.1.7-CON-009 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## الغرض

توثيق ضوابط أمن الحاويات الاثني عشر (§12.1) والاعتبارات الإضافية (§12.2) — بمبدأ **Security by Design** وبالحرفية الحاكمة: **"عدم اعتبار Container Isolation بديلاً عن Security Architecture"** — بجرد فعلي للفجوات.

## النطاق

الضوابط الاثنا عشر · الاعتبارات الإضافية الثمانية · الفجوات الموثقة.

## التفاصيل التقنية

### 1) الضوابط الاثنا عشر (§12.1 — بالمعرفات الحرفية) مقابل الجسد

| ID | Control | الحالة مقابل الجسد |
|---|---|---|
| SEC-CON-001 | Non-Root User | **فجوة موثقة** — Dockerfiles بلا USER (القرار: ADR-11175/11176) |
| SEC-CON-002 | Minimal Base Images | منفذ جزئياً — slim/alpine قائمان |
| SEC-CON-003 | Pinned Base Images | جزئي — tags مثبتة (python:3.12-slim · node:20-alpine) · **digests تقييم** بقرار |
| SEC-CON-004 | Image Scanning | معلق بالتنفيذ — أداة الفحص بقرار معتمد |
| SEC-CON-005 | Secret Protection | **منفذ** — .dockerignore (**/.env) + .gitignore (.env) + صفر أسرار |
| SEC-CON-006 | Least Privilege | معيار التطبيق مع non-root |
| SEC-CON-007 | Network Isolation | **منفذ** — شبكة compose الداخلية |
| SEC-CON-008 | Port Restriction | **فجوة موثقة** — الربط الواسع الأربعة (ADR-1426/1429) |
| SEC-CON-009 | Dependency Auditing | قائم بالكود (ruff · pytest) — audit الحاويات بقرار |
| SEC-CON-010 | Image Provenance | معيار تقييم — بلا بناء فعلي الآن |
| SEC-CON-011 | Runtime Restrictions | تقييم (Capabilities · Read-Only FS — §12.2) |
| SEC-CON-012 | Supply Chain Security | معيار شامل — Lockfiles + Provenance + Scanning |

### 2) الاعتبارات الإضافية الثمانية (§12.2 حرفياً)

تجنب `privileged: true` إلا لسبب موثق ومعتمد · عدم مشاركة Docker Socket مع التطبيقات دون مبرر أمني · تقييم Read-Only Root Filesystem · استخدام Linux Capabilities بأقل قدر ممكن · تقييم Resource Limits · **تجنب استخدام latest في الصور الحرجة** (القائم متسق — tags مثبتة بلا latest) · مراجعة Dockerfile قبل دمجه · **"عدم اعتبار Container Isolation بديلاً عن Security Architecture"** (الحرفية الحاكمة — متسقة مع مبدأ BE-016 الحقيقة النهائية).

### 3) الاستراتيجية المستهدفة

الضوابط الاثنا عشر معيار اعتماد أي Image (بقرار ADR-11183) — الفجوتان الموثقتان (Non-Root · Port Restriction) تُغلقان بأول إعادة كتابة معتمدة — والفحص (Scanning) مرحلة CI مستقبلية (CON-014) — وكل ضابط يوثق بحالته قبل بوابة التنفيذ.

## الاعتماديات

[environment-configuration-strategy.md](environment-configuration-strategy.md) · [../backend/backend-security-specification.md](../backend/backend-security-specification.md) — BE-016 · [../local-services/security-specification.md](../local-services/security-specification.md) — LS-013 · قرار ADR-11182/11183.

## معايير القبول

AC-13 (توثيق Container Security) — الاثنا عشر بالمعرفات والحرفية · AC-10 (تكامل التسريبات).

## المراجع

- [network-design.md](network-design.md) — SEC-CON-007/008 · [../local-services/adr-register.md](../local-services/adr-register.md) — ADR-1429.
