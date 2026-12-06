# نظرة عامة على معمارية النظام — GOVSTACK NEXUS

> **المرحلة:** MVB-PH10 (تأسيس المستودع والـ Monorepo) — الحالة: PASS

## الرؤية المعمارية

GOVSTACK NEXUS منصة عالمية لاكتشاف وتصميم وتكامل الحلول الحكومية الرقمية وفق معايير GovStack. المعمارية المختارة تخدم ستة أهداف نشرت في التوجيه الهندسي النهائي:

**Scalability · Maintainability · Security · Interoperability · Extensibility · Modularity**

## مكوّنات المعمارية الثلاثة

### 1. Backend — Modular Monolith + DDD + Clean Architecture

- Django + Django REST Framework مع تقسيم صارم إلى Bounded Contexts.
- كل وحدة أعمال رباعية الطبقات: `Domain` (نقي بلا Django) ← `Application` ← `Infrastructure` ← `Presentation`.
- يعتمد طبقة المجال على الأساسات المشتركة في `apps/backend/shared/` فقط.
- التفاصيل الكاملة: [docs/domain-driven-design/module-template.md](../domain-driven-design/module-template.md).

### 2. Frontend — Next.js App Router + Feature-Sliced Design

- تطبيق واحد متعدد البوابات (REP-002) بخمس مساحات عبر Route Groups.
- طبقات FSD: app / pages / widgets / features / entities / processes / shared.
- **ملاحظة توافق مهمة:** Next.js يحجز `src/pages/` لنظام التوجيه القديم، لذا تحتفظ طبقة FSD `pages` بملفات `.ts` فقط (تُستبعد عبر `pageExtensions: ["tsx","jsx"]` في next.config.mjs) ويعيش تركيب JSX للصفحات في `widgets` — والاتجاه `pages → widgets` مسموح في FSD.

### 3. Monorepo — pnpm Workspaces + Turborepo

- المستودع موحد (REP-001): `apps/` للتطبيقات و`packages/` للحزم المشتركة.
- بناء واختبار منسق عبر `turbo.json` مع كاش المخرجات.

## المخطط المفاهيمي

```
┌────────────────────────────────────────────────────────────┐
│                    المستودع الموحد (Monorepo)               │
│                                                            │
│  ┌─────────────┐   OpenAPI Contract   ┌─────────────────┐  │
│  │  apps/web   │ ◄──────────────────► │  apps/backend   │  │
│  │  Next.js    │   packages/api-      │  Django Mod.    │  │
│  │  (5 Portals)│   contracts          │  Monolith (DDD) │  │
│  └──────┬──────┘                      └────────┬────────┘  │
│         │                                       │           │
│  ┌──────▼───────────────────────────────────────▼────────┐ │
│  │   packages/* : ui · design-system · shared-types ·    │ │
│  │   i18n · utilities · api-client · api-contracts       │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                            │
│  ┌───────────────────────────┐  ┌───────────────────────┐  │
│  │ integrations/govstack     │  │ infrastructure/docker │  │
│  │ مواصفات · بلوكات · محولات │  │ PostgreSQL · Redis ·  │  │
│  │ توافق · مطابقة            │  │ Celery · البيئات      │  │
│  └───────────────────────────┘  └───────────────────────┘  │
└────────────────────────────────────────────────────────────┘
```

## تدفق الاعتماديات المسموح

```
Presentation → Application → Domain
     │               │            ▲
     └──► Infrastructure ────────┘   (Infrastructure ينفذ عقود Domain)
```

**القاعدة الذهبية:** لا شيء يعتمد على Infrastructure إلا عبر العقود المعرفة في Domain (Dependency Inversion).

## وثائق معمارية مرتبطة

- [بنية المستودع الكاملة](repository-structure.md)
- [النموذج المرجعي للوحدات (DDD)](../domain-driven-design/module-template.md)
- [قرارات البنية ADR](../decisions/README.md)
