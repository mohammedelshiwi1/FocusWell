# -*- coding: utf-8 -*-
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'FocusWell.settings')
django.setup()

from app.models import Problem

# Delete existing problems
Problem.objects.all().delete()

# Add problems in English only
problems_data = [
    {
        'title': 'Watching only movie and series summaries',
        'description': 'Wastes a lot of time\nReduces focus and creativity\nAccustoms the brain to quick information instead of deep analysis',
        'solutions': """Practical solutions / Courses you can take instead of summaries:

1. Film and series analysis courses
Learn to write reviews or critiques of films
Analyze characters and plot
Courses on Udemy or Coursera: Film Analysis, Storytelling Techniques

2. Video content creation courses
Turn watching passion into content production
Courses on YouTube Creators Academy, Video Editing

3. Language skill development courses
Watch movies in original version with subtitles
English courses like English Through Movies

4. Creativity and critical thinking courses
Learn how to think critically and analyze
Courses like Critical Thinking, Creative Writing

5. Alternative practical activity
Write a personal summary for each movie with your opinion""",
        'title_en': 'Watching only movie and series summaries',
        'description_en': 'Wastes a lot of time\nReduces focus and creativity\nAccustoms the brain to quick information instead of deep analysis',
        'solutions_en': """Practical solutions / Courses you can take instead of summaries:

1. Film and series analysis courses
Learn to write reviews or critiques of films
Analyze characters and plot
Courses on Udemy or Coursera: Film Analysis, Storytelling Techniques

2. Video content creation courses
Turn watching passion into content production
Courses on YouTube Creators Academy, Video Editing

3. Language skill development courses
Watch movies in original version with subtitles
English courses like English Through Movies

4. Creativity and critical thinking courses
Learn how to think critically and analyze
Courses like Critical Thinking, Creative Writing

5. Alternative practical activity
Write a personal summary for each movie with your opinion"""
    },
    {
        'title': 'Excessive gaming',
        'description': 'Turning gaming from hobby to profession\nStreaming and YouTube Gaming: If they love playing, they can create a YouTube channel or stream on Twitch.',
        'solutions': """Courses:

"YouTube Creator Academy" → Free and teaches everything about creating a channel and making money.

Courses on Udemy or Coursera about Twitch Streaming & Content Creation.

Choosing suitable games: Popular games with large audiences like Fortnite, Minecraft, Valorant, Roblox, or strategy games.

---

2️⃣ Game Testing and QA (Quality Assurance)

Game companies are always looking for people to test their games before official release.

Required skills: Patience, accuracy, and error observation.

Courses:

Udemy: "Game Testing / QA Testing"

LinkedIn Learning: "Software Testing for Games"

---

3️⃣ Game Development / Modding

If they love modifying games or creating in-game content (mods), they can sell them or become famous.

Courses:

Unity / Unreal Engine Courses → Learn game development.

Modding Tutorials on YouTube for beginners.

---

4️⃣ Esports

If their level is very high, they can participate in competitions. Prizes can be large sometimes.

Esports training courses available on Udemy and Coursera to strengthen strategic playing skills.

---

5️⃣ Designing gaming-related content

Guides, Tips & Tricks, or Blogging about games.

Tools: Canva, WordPress, Medium.

Courses: "Content Creation for Gaming" on Udemy.""",
        'title_en': 'Excessive gaming',
        'description_en': 'Turning gaming from hobby to profession\nStreaming and YouTube Gaming: If they love playing, they can create a YouTube channel or stream on Twitch.',
        'solutions_en': """Courses:

"YouTube Creator Academy" → Free and teaches everything about creating a channel and making money.

Courses on Udemy or Coursera about Twitch Streaming & Content Creation.

Choosing suitable games: Popular games with large audiences like Fortnite, Minecraft, Valorant, Roblox, or strategy games.

---

2️⃣ Game Testing and QA (Quality Assurance)

Game companies are always looking for people to test their games before official release.

Required skills: Patience, accuracy, and error observation.

Courses:

Udemy: "Game Testing / QA Testing"

LinkedIn Learning: "Software Testing for Games"

---

3️⃣ Game Development / Modding

If they love modifying games or creating in-game content (mods), they can sell them or become famous.

Courses:

Unity / Unreal Engine Courses → Learn game development.

Modding Tutorials on YouTube for beginners.

---

4️⃣ Esports

If their level is very high, they can participate in competitions. Prizes can be large sometimes.

Esports training courses available on Udemy and Coursera to strengthen strategic playing skills.

---

5️⃣ Designing gaming-related content

Guides, Tips & Tricks, or Blogging about games.

Tools: Canva, WordPress, Medium.

Courses: "Content Creation for Gaming" on Udemy."""
    },
    {
        'title': 'Social media addiction',
        'description': 'Consumes enormous time\nCauses anxiety and depression\nReduces focus and productivity',
        'solutions': """Solutions:

1. Set specific usage times
Use apps like Freedom or StayFocusd to limit time.

2. Practice sports and outdoor activities
Replace social media time with real activities.

3. Learn new skills
Courses on Coursera or Udemy about programming, design, etc.

4. Real social interaction
Meet real friends instead of virtual ones.

5. Practice meditation and yoga
Helps reduce anxiety and improve focus.""",
        'title_en': 'Social media addiction',
        'description_en': 'Consumes enormous time\nCauses anxiety and depression\nReduces focus and productivity',
        'solutions_en': """Solutions:

1. Set specific usage times
Use apps like Freedom or StayFocusd to limit time.

2. Practice sports and outdoor activities
Replace social media time with real activities.

3. Learn new skills
Courses on Coursera or Udemy about programming, design, etc.

4. Real social interaction
Meet real friends instead of virtual ones.

5. Practice meditation and yoga
Helps reduce anxiety and improve focus."""
    },
    {
        'title': 'Online shopping addiction',
        'description': 'Leads to debts\nCauses guilt\nConsumes time searching for deals',
        'solutions': """Solutions:

1. Set a monthly budget
Set a maximum spending limit.

2. Look for free alternatives
Like libraries, sports, hobbies.

3. Practice saving
Set saving goals instead of buying.

4. Stay away from shopping sites
Use site blockers.

5. Focus on important things
Like health, relationships, education.""",
        'title_en': 'Online shopping addiction',
        'description_en': 'Leads to debts\nCauses guilt\nConsumes time searching for deals',
        'solutions_en': """Solutions:

1. Set a monthly budget
Set a maximum spending limit.

2. Look for free alternatives
Like libraries, sports, hobbies.

3. Practice saving
Set saving goals instead of buying.

4. Stay away from shopping sites
Use site blockers.

5. Focus on important things
Like health, relationships, education."""
    }
]

for data in problems_data:
    Problem.objects.create(**data)

print('Problems added successfully')