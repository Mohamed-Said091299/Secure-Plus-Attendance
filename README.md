نظام تسجيل تشغيل الأفراد - مشروع كامل (MVP)

هذا الأرشيف يحوي بنية مشروع جاهزة للاختبار محلياً:
- backend (FastAPI) مع OCR باستخدام Google Cloud Vision (نماذج تعليمية)
- frontend (React) واجهة رفع بسيطة
- docker-compose لتشغيل الخدمات محلياً
- ملفات عيّنات (sample roster, sample image placeholder)

**هام:** لا تُضع ملف service-account.json في هذا الأرشيف. يجب إضافة ملف الاعتمادات الخاص بـ Google Cloud بنفسك وتعيين متغير البيئة GOOGLE_APPLICATION_CREDENTIALS أو وضع الملف في backend/service-account.json قبل التشغيل.

خطوات سريعة للتشغيل محلياً:
1. فك الضغط: unzip attendance-automation.zip
2. انتقل للمجلد backend: cd attendance-automation/backend
3. ثبت الاعتمادات: pip install -r requirements.txt
4. حدد متغير البيئة GOOGLE_APPLICATION_CREDENTIALS أو ضع service-account.json في المجلد backend
5. شغّل السيرفر: uvicorn app:app --host 0.0.0.0 --port 8000
6. ابحث عن الواجهة في frontend أو استخدم Postman لرفع ملف إلى http://localhost:8000/upload

تعلميات إضافية موجودة داخل المستند التفصيلي في المستودع.
