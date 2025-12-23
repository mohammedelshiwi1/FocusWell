# -*- coding: utf-8 -*-
from app.models import Problem

# Delete existing problems
Problem.objects.all().delete()

# Add problems
problem1 = Problem.objects.create(
    title='مشاهدة ملخص الأفلام والمسلسلات فقط',
    description='بيهدر وقت كبير\nبيقلل التركيز والإبداع\nبيعوّد الدماغ على المعلومة السريعة بدل التحليل العميق',
    solutions="""الحلول العملية / كورسات ممكن تدخل فيهم بدل الملخصات:

1. كورسات تحليل أفلام ومسلسلات
تعلم كتابة مراجعة أو نقد للفيلم
تحليل الشخصيات والقصة
كورسات على Udemy أو Coursera: Film Analysis, Storytelling Techniques

2. كورسات صناعة محتوى فيديو
تحويل حب المشاهدة لإنتاج محتوى
كورسات على YouTube Creators Academy, Video Editing

3. كورسات تطوير مهارات اللغة
مشاهدة الأفلام بالنسخة الأصلية مع ترجمة
كورسات لغة إنجليزية مثل English Through Movies

4. كورسات الإبداع والتفكير النقدي
تعلم كيفية التفكير النقدي والتحليل
كورسات مثل Critical Thinking, Creative Writing

5. نشاط عملي بديل
كتابة ملخص شخصي لكل فيلم مع رأيك"""
)

problem2 = Problem.objects.create(
    title='اللعب المفرط',
    description='التحول من لعب للهواية لمهنة\nStreaming وYouTube Gaming: لو بيحب يلعب، ممكن يعمل قناة على يوتيوب أو ستريم على تويتش.',
    solutions="""كورسات:

"YouTube Creator Academy" → مجاني وبيعلّمه كل حاجة عن إنشاء قناة وكسب فلوس.

كورسات على Udemy أو Coursera عن Twitch Streaming & Content Creation.

اختيار الألعاب المناسبة: ألعاب شائعة فيها جمهور كبير زي Fortnite، Minecraft، Valorant، Roblox، أو الألعاب الاستراتيجية.

---

2️⃣ اختبارات الألعاب وQA (Quality Assurance)

شركات الألعاب دايمًا بتدور على ناس تجرب ألعابهم قبل ما تنزل رسمي.

مهارات مطلوبة: صبر، دقة، وملاحظة الأخطاء.

كورسات:

Udemy: "Game Testing / QA Testing"

LinkedIn Learning: "Software Testing for Games"

---

3️⃣ تطوير الألعاب / المودات (Modding)

لو بيحب يعدل في الألعاب أو يصنع محتوى داخل اللعبة (مودات)، ممكن يبيعها أو يشتهر بيها.

كورسات:

Unity / Unreal Engine Courses → تعلم تطوير الألعاب.

Modding Tutorials على YouTube للمبتدئين.

---

4️⃣ الرياضات الإلكترونية (Esports)

لو مستواه عالي جدًا، ممكن يشارك في مسابقات. الجوائز فيها ممكن تكون كبيرة أحيانًا.

كورسات تدريب Esports موجودة على Udemy وCoursera لتقوية مهارات اللعب الاستراتيجي.

---

5️⃣ تصميم محتوى مرتبط بالألعاب

Guides، Tips & Tricks، أو Blogging عن الألعاب.

أدوات: Canva، WordPress، Medium.

كورسات: "Content Creation for Gaming" على Udemy."""
)

print('Problems added successfully')