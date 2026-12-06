# =====================================================================
# صورة الـ Backend (Django) — GOVSTACK NEXUS
# البناء من جذر المستودع: docker build -f infrastructure/docker/backend.Dockerfile .
# =====================================================================
FROM python:3.12-slim                                    # الصورة الأساسية: بايثون 3.12 خفيفة

ENV PYTHONDONTWRITEBYTECODE=1                            # منع كتابة ملفات البايت كود داخل الحاوية
ENV PYTHONUNBUFFERED=1                                   # إخراج السجلات فوراً بدون تخزين مؤقت

WORKDIR /app                                             # مجلد العمل داخل الحاوية

COPY apps/backend/pyproject.toml ./pyproject.toml        # نسخ ملف الاعتماديات أولاً (استغلال طبقات الكاش)
RUN pip install --no-cache-dir "."                       # تثبيت الاعتماديات الإنتاجية مسبقاً

COPY apps/backend/ .                                     # نسخ كود الـ Backend كاملاً

EXPOSE 8000                                              # إعلان منفذ الخدمة

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"] # الأمر الافتراضي: خادم تطوير (الإنتاج: gunicorn/uvicorn)
