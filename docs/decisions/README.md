# فهرس قرارات البنية (Architecture Decision Records)

> **المشروع:** GOVSTACK NEXUS — تنظيم السجلات وفق مواصفة المرحلة MVB-PH10.1 (القسم 10)
> **السجل المركزي التفاعلي:** [docs/architecture/repository/repository-decisions.md](../architecture/repository/repository-decisions.md)

المستودع يعتمد **سجلين متكاملين** للقرارات:

## السجل الأول: قرارات التخطيط الرسمية (Phase 10.1 — ADR-XXXX)

القرارات الاستراتيجية المقدمة رسمياً للاعتماد، بالبنية الإلزامية (Context / Decision / Alternatives / Consequences / Approval) وStatus: Proposed:

| القرار   | العنوان                         | الملف                                                            | الحالة   |
| -------- | ------------------------------- | ---------------------------------------------------------------- | -------- |
| ADR-0001 | استراتيجية Monorepo             | [ADR-0001-monorepo-strategy.md](ADR-0001-monorepo-strategy.md)   | Proposed |
| ADR-0002 | Modular Monolith للـ Backend    | [ADR-0002-modular-monolith.md](ADR-0002-modular-monolith.md)     | Proposed |
| ADR-0003 | إطار الواجهة الأمامية (Next.js) | [ADR-0003-frontend-framework.md](ADR-0003-frontend-framework.md) | Proposed |
| ADR-0004 | إطار الـ Backend (Django)       | [ADR-0004-backend-framework.md](ADR-0004-backend-framework.md)   | Proposed |
| ADR-0005 | استراتيجية API-First (OpenAPI)  | [ADR-0005-api-first-strategy.md](ADR-0005-api-first-strategy.md) | Proposed |

## السجل الثاني: قرارات التنفيذ (سجل adr- — من تنفيذ المرحلة 10)

القرارات التفصيلية التي نُفذت خلال تأسيس المرحلة 10 (12 قراراً) وتُهيّأ الآن للاعتماد الرسمي عبر السجل الأول:

| الملف                                                                      | القرار                                                      |
| -------------------------------------------------------------------------- | ----------------------------------------------------------- |
| [adr-0001-monorepo.md](adr-0001-monorepo.md)                               | نموذج المستودع الموحد                                       |
| [adr-0002-single-multi-portal.md](adr-0002-single-multi-portal.md)         | تطبيق ويب واحد متعدد البوابات                               |
| [adr-0003-django-modular-monolith.md](adr-0003-django-modular-monolith.md) | Django Modular Monolith                                     |
| [adr-0004-bounded-contexts.md](adr-0004-bounded-contexts.md)               | حدود Bounded Contexts                                       |
| [adr-0005-pnpm.md](adr-0005-pnpm.md)                                       | إدارة الحزم عبر pnpm                                        |
| [adr-0006-turborepo.md](adr-0006-turborepo.md)                             | تنسيق البناء عبر Turborepo                                  |
| [adr-0007-pyproject-toml.md](adr-0007-pyproject-toml.md)                   | اعتماديات Python عبر pyproject.toml                         |
| [adr-0008-openapi-contracts.md](adr-0008-openapi-contracts.md)             | عقود API عبر OpenAPI                                        |
| [adr-0009-docker-compose.md](adr-0009-docker-compose.md)                   | بنية التطوير عبر Docker Compose                             |
| [adr-0010-git-github.md](adr-0010-git-github.md)                           | Git + GitHub — **محدث إلى Git Flow المبسط** وفق مواصفة 10.1 |
| [adr-0011-markdown-docs.md](adr-0011-markdown-docs.md)                     | التوثيق بصيغة Markdown داخل المستودع                        |
| [adr-0012-env-based-config.md](adr-0012-env-based-config.md)               | الإعدادات عبر ملفات البيئة                                  |

## خريطة الربط بين السجلين

| ADR تخطيط (Phase 10.1)    | قرار تنفيذ مرتبط               |
| ------------------------- | ------------------------------ |
| ADR-0001 Monorepo         | adr-0001 + adr-0005 + adr-0006 |
| ADR-0002 Modular Monolith | adr-0003 + adr-0004            |
| ADR-0003 Frontend         | adr-0002                       |
| ADR-0004 Backend          | adr-0003 + adr-0007            |
| ADR-0005 API-First        | adr-0008                       |

## دورة حياة القرار

```
Proposed → Under Review → Approved → Implemented → (Superseded | Deprecated)
```

**القاعدة الإلزامية:** لا يُعتبر القرار Proposed قراراً معتمداً حتى تتم مراجعته والموافقة عليه، وتوثيق الاسم والتاريخ في قسم **Approval** داخل ملف القرار.

## عملية اعتماد قرارات جديدة

1. قدم ADR بحالة **Proposed** في PR مستقل أو ضمن PR الميزة (بالبنية الإلزامية أعلاه).
2. ناقش القرار في مراجعة الكود (Architecture Gate).
3. عند الاعتماد: سجل المعتمِد والتاريخ في قسم Approval، وحدّث [repository-decisions.md](../architecture/repository/repository-decisions.md)، وسجل التغيير في CHANGELOG.md.
