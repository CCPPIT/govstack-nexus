# =====================================================================
# صورة الواجهة الأمامية (Next.js) — GOVSTACK NEXUS
# البناء من جذر المستودع: docker build -f infrastructure/docker/web.Dockerfile .
# =====================================================================
FROM node:20-alpine                                      # الصورة الأساسية: Node.js 20 خفيفة

RUN corepack enable                                      # تفعيل corepack لاستخدام pnpm من packageManager

WORKDIR /repo                                            # مجلد العمل: جذر الـ Monorepo داخل الحاوية

COPY package.json pnpm-workspace.yaml ./                 # نسخ ملفات الجذر أولاً (استغلال كاش الطبقات)
COPY pnpm-lock.yaml* ./                                  # نسخ ملف القفل إن وُجد (اختياري في التطوير)
COPY packages ./packages                                 # نسخ حزم العمل المشتركة
COPY apps/web ./apps/web                                 # نسخ تطبيق الويب

RUN corepack pnpm install --no-frozen-lockfile           # تثبيت اعتماديات Monorepo كاملة

EXPOSE 3000                                              # إعلان منفذ الخدمة

CMD ["corepack", "pnpm", "--filter", "@nexus/web", "dev"] # الأمر الافتراضي: وضع التطوير (الإنتاج: next build && next start)
