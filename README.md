# CS101 Python Tutor

An interactive tutoring site for a university "Introduction to Computer Science" (CS101) course, built to help a friend studying at a military school learn Python programming.

**Live demo:** https://modelscope.cn/studios/zhenyuzhu20071212/cs101-python-tutor

## What's inside

- 7 chapters of course content, from computer basics to functions and beyond
- 19 auto-graded programming exercises with an in-browser Python sandbox
- 28 quizzes with instant feedback
- 11 curated online-course links mapped to each chapter
- An "exam rescue" quick-reference page with searchable key points

## Design notes

- Runs entirely in the browser: learners can read, run code, and get graded without installing anything.
- Access is protected by per-user accounts so the material stays within the intended study group.
- Content is drafted with AI assistance and then manually reviewed against the textbook.

## Roadmap

- AI Q&A assistant for chapter questions (planned with the Grok API)
- Error notebook that auto-collects failed exercises for re-practice
- Difficulty tiers (basic / intermediate / challenge) for every exercise
- Progress export/import so learners can move between devices

## Why I built it

My friend's school network makes it hard to reach many learning platforms, so I built a single self-contained site he can open anywhere. The next step is turning it from a static exercise bank into a real AI tutor that can explain mistakes, not just mark them wrong.


## Tests & judge demo

Run `python3 -m unittest test_exercises -v` — 10 exercises with stdout-capture tests mirroring the site's judge. `judge_demo.py` is a minimal stdin/stdout judge (AC/WA/TLE/RE verdicts) with a built-in demo.
