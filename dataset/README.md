---
license: cc-by-4.0
language:
- en
pretty_name: Automation Squad free AI lessons and prompts
tags:
- prompts
- tutorials
- ai-assistants
- chatgpt
- claude
- gemini
- grok
size_categories:
- n<1K
configs:
- config_name: prompts
  data_files: prompts/*.jsonl
  default: true
- config_name: lessons
  data_files: lessons/*.jsonl
---

# Automation Squad free AI lessons and prompts

710 ready-to-paste prompts and 375 step-by-step lessons from the free courses at
[automationsquad.ai/learn](https://automationsquad.ai/learn/), covering 47 courses on Grok Bot, Claude, ChatGPT, Gemini, Copilot and AI at work.

- `prompts/`: one file per course, one prompt per row, with its course, lesson and lesson page.
- `lessons/`: one file per course, one lesson per row as Markdown, with what it teaches, the date its facts were checked and its page.

Built by code from the public lesson files. Source and build script:
[github.com/AutomationSquadOS/ai-lessons-and-skills](https://github.com/AutomationSquadOS/ai-lessons-and-skills).

## What was not verified

Facts come from the makers' help pages and named reports, checked on the date in `facts_checked`. Most prompts have not been run.
Prices, plan names and menus change often. The lessons were written with AI help.

## License

CC BY 4.0. Credit "Automation Squad, automationsquad.ai" and link the lesson page.
