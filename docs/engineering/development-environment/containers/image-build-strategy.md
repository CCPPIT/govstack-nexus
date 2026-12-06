# استراتيجية بناء الصور — Image Build Strategy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | استراتيجية البناء (CON-013 — الخرج CON-D13 · §15) |
| **معرف الوثيقة** | MVB-PH11.1.7-CON-013 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## الغرض

توثيق استراتيجية بناء الصور (§15) — المتطلبات العشرة والتسمية المقترحة — بجرد فعلي (بلا بناء — §23: تنزيل Base Images وإنشاء Containers محظور).

## النطاق

المتطلبات العشرة · التسمية · الجسد والفجوات.

## التفاصيل التقنية

### 1) المتطلبات العشرة (§15 حرفياً) — مقابل الجسد

| # | المتطلب | الجسد |
|---|---|---|
| 1 | استخدام Multi-Stage Builds | **فجوة موثقة** — الصوران مرحلة واحدة (CON-004/005) |
| 2 | تقليل Build Context | **منفذ** — .dockerignore (ROOT-006: node_modules · .next · dist · docs · .env ...) |
| 3 | توفير .dockerignore | **منفذ** — القائم بالجذر |
| 4 | استخدام Dependency Lockfiles | **منفذ FE جزئياً/فجوة صريحة**: pnpm-lock قائم لكن `--no-frozen-lockfile` بالتعليق حرفياً · **فجوة BE**: بلا lockfile pip |
| 5 | تجنب الاعتماديات غير الضرورية في Runtime | مقرون بالmulti-stage (القرار) |
| 6 | توحيد Image Naming Convention | مقترح أدناه — بلا صور مبنية |
| 7 | توثيق Build Arguments | معيار الكتابة المستقبلية — بلا Args قائمة |
| 8 | الفصل بين Build-Time وRuntime Configuration | معيار متسق مع §9.1 |
| 9 | فحص Images بعد البناء | مقرون بSEC-CON-004 — بقرار |
| 10 | قابلية إعادة البناء قدر الإمكان | Lockfiles + tags مثبتة |

### 2) التسمية المقترحة (§15) — بالحرفية

`govstack-nexus-web` · `govstack-nexus-api` · `govstack-nexus-worker` — **"هذه أسماء مقترحة وليست أسماء Images تم إنشاؤها"** — ومتسقة مع أسماء الحاويات القائمة (nexus-web · nexus-backend · nexus-celery) مع تمييز Image/Container (§3.2) — والاعتماد بقرار ADR-11185/التنفيذ.

### 3) بناء من جذر المستودع

التعليقان الحرفيان بالصورتين: **"البناء من جذر المستودع: docker build -f infrastructure/docker/backend.Dockerfile ."** وواجهتها — نمط سياق موحد (جذر) يخدم .dockerignore القائم — يوثق معياراً لأي Dockerfile لاحق.

### 4) الاستراتيجية المستهدفة

إغلاق الفجوات الثلاث (multi-stage · frozen-lockfile للحاويات · lockfile pip) بقراري ADR-11175/11176 معتمدين — ثم البناء والفحص بأوامر §18 التوثيقية — **بلا بناء الآن** (§23) — وكل صورة مراجعة Dockerfile قبل الدمج (§12.2).

## الاعتماديات

[frontend-dockerfile-specification.md](frontend-dockerfile-specification.md) · [backend-dockerfile-specification.md](backend-dockerfile-specification.md) · [ci-integration-proposal.md](ci-integration-proposal.md) — CON-014.

## معايير القبول

AC-04/AC-05 (تقاطع الاستراتيجيتان) — العشرة بالجسد · AC-13 (تقاطع الأمن — Pinned/Provenance).

## المراجع

- [.dockerignore](../../../../.dockerignore) — ROOT-006 · [docker-runtime-evaluation.md](docker-runtime-evaluation.md) — BuildKit.
