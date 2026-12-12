# GitHub والفريق

الفولدر الحالي نسخة ملفات. الخطة دي تتطبّق في الريبو المشترك بعد تحديد رابطه والفرع الأساسي (المقترح `main`).

| Branch | عنوان الـ PR | المطلوب في المراجعة |
| --- | --- | --- |
| `backend/v1-foundation` | `Backend v1: Docker, migrations and JWT` | Docker والـ health، migration 0001، Register/Login/Refresh/Logout، عقد Version 1 |
| `backend/v2-student-journey` | `Backend v2: onboarding, assessment and skill gap` | migration 0002، حسابات Version 1 بعد الترقية، رحلة الطالب والكتالوج وعقد Version 2 |
| `backend/v3-roadmap` | `Backend v3: roadmap and progress` | migration 0003، الـ graph، unit tests، حفظ التقدم، ومعاينة وتأكيد الخطة وعقد Version 3 |

استخدم PR لكل مرحلة، وافتح اللي بعدها من المرحلة السابقة لو لسه ما ادمجتش. بعد الدمج حدّث قاعدة الـ PR التالي إلى `main`. لو هتستورد النسخة الحالية كاملة في PR واحد، استخدم `backend/initial-import` واطلب مراجعة المراحل الثلاث حسب الجدول واختبر كل وضع تشغيل. كل إصدار يتحدد بـ `BACKEND_RELEASE` في Docker.

## نقاط المراجعة مع الزملاء

- **Nour** تراجع فتح Swagger في كل مرحلة، الـ JSON body للـ Login، Bearer JWT، عرض الحقول من الـ Onboarding وآلية refresh في الـ frontend.
- **Aya** تراجع الـ 12 Career IDs والـ skill IDs والـ aliases، الأسئلة والاختيارات ومستوى كل سؤال. الاستكشاف يرسل `career_id: null` والصفحة تبدأ من مهارات تأسيسية.
- **Mayada** تراجع علاقات الـ prerequisites واتجاهها من الأساس للمهارة اللي تعتمد عليه، أوزان الـ Gap، انتقال الحالات، وحقول Focus View ومعاينة الخطة.

جاهز يتشارك مع الفريق بعد مراجعة الـ API contract. لكل PR أرفق رقم الـ release، إزاي اتجرّب بـ Docker، ورابط ملف OpenAPI الخاص بيه، ونتيجة `pytest`. البيانات المحلية و`.env` والـ virtualenv مستبعدة من Git.
