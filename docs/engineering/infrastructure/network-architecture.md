# مواصفات معمارية الشبكات — Network Architecture Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية الشبكات (D-111603 — §7) |
| **معرف الوثيقة** | MVB-PH11.1.16-D-111603 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §28) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.16 — ضمن 11.1 |

## الغرض

توثيق تصميم الشبكات (§7) — بالحرفية الحاكمة: **"لا تعرض PostgreSQL مباشرة للإنترنت"** — بجرد فعلي.

## النطاق

الأهداف السبعة · التقسيم · المكونات العشرية · المتطلبات · جدول المسارات.

## التفاصيل التقنية

### 1) الأهداف (§7.1) والتقسيم المنطقي (§7.2)

Secure Communication · Network Segmentation · Controlled Internet Access · Internal Service Communication · Database Isolation · Monitoring Access · Administrative Access Control — والتقسيم (Public Internet → Public Edge Layer → Application Gateway → Frontend Subnet + Backend Subnet → Data Subnet + Internal Services → PostgreSQL) — **والجسد الحي**: شبكة compose الافتراضية المحلية (dev — بلا VPC فعلي — §27) والقواعد بcompose (ports البوابة المجمدة) — والتقسيم نمط التصميم المستقبلي (ADR-111603).

### 2) المكونات (§7.3 — العشرة)

VPC / VNet · Public Subnet · Private Subnet · Routing Tables · Security Groups · Network ACLs · NAT Gateway · Load Balancer · DNS · TLS — **وصفرها فعلياً** (لا VPC ولا Subnets ولا Firewall Rules — §27 حرفياً: "إنشاء VPC أو VNet" و"إنشاء Subnets أو Firewall Rules" خارج النطاق).

### 3) المتطلبات (§7.4 — السبعة) وجدول المسارات (§7.5)

**"لا تعرض PostgreSQL مباشرة للإنترنت"** · "لا تسمح باتصالات غير مطلوبة بين المكونات" · "افصل قواعد البيانات عن Public Network" · "استخدم TLS للاتصالات المناسبة" · "طبّق Network Segmentation" · "راجع Inbound وOutbound Rules" · "وثق مسارات الاتصال بين الخدمات" — والجدول السبعة عشري: User Browser→Frontend (HTTPS) · Frontend→Backend API (HTTPS) · Backend→PostgreSQL (Private Network) · Backend→Redis (Private Network) · Backend→Object Storage (Controlled Access) · Monitoring→Application (Telemetry/Restricted) — **"المنافذ والبروتوكولات التفصيلية يجب تحديدها بناءً على Runtime الفعلي والتصميم المعتمد"** — والجسد: PostgreSQL وRedis شبكة داخلية بالcompose (ports محدودة بlocalhost الحي — سلف CON).

## الاعتماديات

[../development-environment/cicd/deployment-security.md](../development-environment/cicd/deployment-security.md) — أمن النشر سلفاً · [infrastructure-architecture.md](infrastructure-architecture.md) — الطبقات · قرار ADR-111603.

## معايير القبول

AC-03 (توثيق Network Segmentation) — السبعة والعشرة والجدول بالحرفية.

## المراجع

- [../../../infrastructure/docker/docker-compose.yml](../../../infrastructure/docker/docker-compose.yml) — الشبكة الحية · [edge-infrastructure.md](edge-infrastructure.md) — D-111604 · قرار ADR-111603.
