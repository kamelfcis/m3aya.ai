# Ma3aya Backend · Version 1

تأسيس FastAPI وPostgreSQL وAlembic وJWT.

1. ثبّت [Docker Desktop](https://docs.docker.com/compose/install/) وافتحه.
2. افتح فولدر `backend` وانسخ `.env.example` إلى `.env`. من PowerShell استخدم `Copy-Item .env.example .env`.
3. غيّر `JWT_SECRET` لقيمة عشوائية خاصة بيك ثم نفّذ `docker compose up -d --build --wait`.
4. افتح [Swagger](http://localhost:8000/docs). سجّل حساب واعمل Login، والصق `access_token` في Authorize.

ملف OpenAPI [Version 1](docs/openapi-v1.json). الـ base path هو `/api/v1`. تشغيل `docker compose down` بيوقف الحاويات ويحتفظ ببيانات PostgreSQL في الـ volume.

شغّل الاختبارات على PostgreSQL باستخدام `docker compose exec -e MA3AYA_TEST_POSTGRES=1 api python -m pytest -q -p no:cacheprovider`.
