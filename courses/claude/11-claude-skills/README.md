# Claude skills

**Lesson page:** [automationsquad.ai/learn/claude/claude-skills/](https://automationsquad.ai/learn/claude/claude-skills/)  
**Course:** [Claude](../README.md), lesson 11

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to teach Claude your way of doing one job, so you never explain it again.

**Have ready:** one job you did this week and will do again, plus one good past result. Skills work on every plan.

## What a skill is

A skill is a folder of instructions that Claude loads for a certain kind of task. Think of the page of notes you would give a new employee: how we do this job, in this order, and what good looks like.

Claude always sees each skill's name and description. It opens the rest only when your request matches. So the description decides whether your skill gets used.

## Steps

1. **Turn on file creation.** Skills need it. Open **Settings**, **Capabilities**, and turn on **Create and edit files** (or **Code execution and file creation**).
2. **Paste the prompt below into a new chat.** Attach one or two good past results with private details removed.
3. **Answer its questions.** Be exact about what annoys you when it goes wrong.
4. **Read what it wrote.** Check the description and every rule. Cut anything you didn't mean.
5. **Save it.** Use the save button on the file. Your list is at claude.ai/customize/skills/yours.
6. **Test it in new chats.** Three requests that should start it, and two that are close but shouldn't.

## Prompt: Have Claude write the skill

Change the first line. Claude asks the rest.

```text
I want to create a skill for this job: [the job, in one sentence].
Interview me first, one question at a time. Ask about:
- what I start with and what the finished result looks like
- the steps I follow, in order
- mistakes to avoid
- what you must ask me instead of guessing
- the words I would type when I want this done
Then write the skill. In the description, say what it does and when to use it.
Keep it short. Leave out anything you already know.
Last, give me three requests that should start it and two that should not.
```

## How to tell it worked

- The skill starts on your three test requests, and stays quiet on the other two.
- The result follows every rule on your list.
- With the skill off, the same request comes out worse. If not, you may not need it.

## If you get stuck

If Claude ignores the skill, the description is probably vague. Add "Use when" and the words you really type. The [checker](https://automationsquad.ai/learn/claude/claude-skills/#tool) finds the usual mistakes.

## More, when you need it

### Why won't my skill start or upload?

| What you see | Likely reason | Try this |
| --- | --- | --- |
| Claude ignores the skill | It is off, or the description is vague | Turn it on. Add “Use when” and the words you really type |
| It works only when you name it | Your words don't match the description | Put your own phrases in it. Until then, say “Use my review reply skill” |
| It starts at the wrong time | The description is too broad | Make it more specific, and say what it is not for |
| The upload fails | Wrong folder name, no SKILL.md, bad characters or a file that is too big | Run the checker, then zip the folder again |
| “Unexpected key” | The header has a field the app doesn't accept | Keep only name, description, license, compatibility, metadata and allowed-tools |
| Skills are greyed out or missing | File creation is off | Turn it on. At work, ask the account owner |
| It skips a step | The file is long, or the rule is buried | Move the rule near the top, shorten the rest and add an example |

### Can I see a finished SKILL.md?

Change the parts in brackets. We wrote this example, the business is made up, and we have not run it.

```text
---
name: replying-to-reviews
description: Drafts short public replies to customer reviews in the shop's own voice, with a private note for the owner. Use when the user pastes a review or asks how to answer a review, star rating or public complaint.
---

# Replying to reviews

## About the business
- Name: [Maple Street Bikes]
- Sign replies as: [Dana, owner]
- Contact for problems: [phone or email]

## Steps
1. Find the star rating and the main point of the review.
2. If the review names a problem, ask the user what happened, unless they already said.
3. Draft one public reply of 30 to 80 words.
4. Add a private note: what to check, and who should do it.

## Rules
- Mention one specific detail from the review.
- Do not argue, blame the customer or guess what happened.
- Do not share private details, such as an order, address or bill.
- Do not offer money, a refund or a discount in the public reply. Put that idea in the private note.
- If the review mentions an injury, a threat or a lawyer, do not draft a reply. Tell the user to get advice first.
- Never post anything. The user posts the reply.

## Format
Public reply:
[text]

Private note:
[one to three lines]

## Example
Review: "2 stars. Nice staff but my brake repair took nine days."
What the user said: A part arrived late and nobody called.

Public reply:
Thank you for the kind words about our staff. Nine days is a long wait for a brake repair, and we should have called you when the part was late. I would like to put this right. Please reach me at [contact]. Dana, owner

Private note:
Check who tells customers about late parts. Dana to call today.
```

### What are the rules for the file?

Put the folder in a ZIP file, with SKILL.md inside the folder, then upload it from your skills page.

| Part | The rule | Good | Bad |
| --- | --- | --- | --- |
| name | Up to 64 characters. Lowercase letters, numbers and hyphens. Not “claude” or “anthropic” | replying-to-reviews | Claude Review Tool |
| description | Up to 1,024 characters. What it does and when to use it. No tags like <this> | Drafts replies to customer reviews. Use when the user pastes a review | Helps with reviews |
| Instructions | Under 500 lines is the advice | Steps, rules and one example | An essay on why reviews matter |

### Skill, Project, connector or plugin?

A [connector](https://automationsquad.ai/mcp-servers/) gives Claude access to an app. A skill tells it how to do the job once it has access.

| Name | What it holds | When it applies | Example |
| --- | --- | --- | --- |
| Plain prompt | One request | This chat only | Make this email shorter |
| Custom instructions | Your general preferences | All your chats | Use US dollars and short answers |
| Project | Background files and instructions | Every chat inside that Project | Everything about one client |
| Skill | A method for one job | When a request matches, in any chat | How we answer a bad review |
| Connector (uses MCP) | A sign-in to another service | When Claude needs that service | Read this week's calendar |
| Plugin | Skills, connectors and helper agents in one package | After you add it | A ready-made sales or finance setup |

### Which ready-made skills are worth a look?

Excel, Word, PowerPoint and PDF are built in. The others come from Anthropic's public set, which it says is for demonstration and learning. For more, with what is inside each one, see [Claude skills and plugins](https://automationsquad.ai/claude-skills/).

| Skill | What it does | Good to know |
| --- | --- | --- |
| xlsx, docx, pptx, pdf | Create and edit Excel, Word, PowerPoint and PDF files | Already in the Claude app. No upload needed |
| skill-creator | Interviews you, then writes, tests and improves a skill | Some of its testing works only outside normal chat |
| doc-coauthoring | Walks you through writing a proposal or similar document | Useful for long pieces, slow for short ones |
| internal-comms | Status reports, updates and other staff messages | A good model to copy, because it is short |
| brand-guidelines | Applies brand colors and fonts | The brand is Anthropic's. Put in your own before you use it |
| canvas-design | Makes posters and other still designs as PNG or PDF | Check the text and spacing before you print |
| frontend-design | Design guidance for web pages and app screens | Most useful in Claude Code |

### Is it safe to install someone else's skill?

Treat it like software. In February 2026, security company Snyk scanned 3,984 skills from two public sites and found security flaws in 36.82%, according to the Cloud Security Alliance.

- **Open every file.** A SKILL.md is plain text. If you can't read a script, don't install the skill.
- **Look for surprises.** Web addresses, requests for passwords or keys, “don't tell the user”, or steps that don't fit the job.
- **Don't rely on your eyes alone.** Researchers showed that orders to the AI can sit in invisible characters. Knowing who made it matters more.
- **Try it with made-up data** in a chat with no connected apps.
- **Or write your own.** Tell Claude what you liked about it and build a fresh one. It often takes less effort than checking a stranger's code.

### Can I share it, or use it in ChatGPT and Gemini?

Sharing inside Claude needs a Team or Enterprise plan. On other plans, send the ZIP file. The format is an open standard, so a plain-text skill can often move.

| App | Who can upload one | How |
| --- | --- | --- |
| ChatGPT | Business, Enterprise, Healthcare and Edu, if the workspace allows it | **Plugins**, **Skills**, **Add**, **Upload from your computer**. ChatGPT scans it first |
| Gemini | Personal accounts, 18 or older. Work and school accounts come later | Upload SKILL.md at gemini.google.com or in the Mac app. Up to 100 MB of files |

## Sources

- What are skills?: https://support.claude.com/en/articles/12512176-what-are-skills
- Use skills in Claude: https://support.claude.com/en/articles/12512180-use-skills-in-claude
- How to create custom skills: https://support.claude.com/en/articles/12512198-how-to-create-custom-skills
- Skills for organizations: https://support.claude.com/en/articles/13119606-provision-and-manage-skills-for-your-organization
- The directory: https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory
- Plugins: https://support.claude.com/en/articles/13837440-use-plugins-in-claude
- Agent Skills overview: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Authoring best practices: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- API limits: https://platform.claude.com/docs/en/build-with-claude/skills-guide
- Skills in Claude Code: https://code.claude.com/docs/en/skills
- Do tasks your way with skills: https://academy.claude.com/courses/claude-101/working-with-skills
- Official example skills: https://github.com/anthropics/skills
- SKILL.md security research note: https://labs.cloudsecurityalliance.org/research/csa-research-note-skill-md-agent-context-poisoning-20260506/
- Skills in ChatGPT: https://help.openai.com/en/articles/20001066-skills-in-chatgpt
- From Gems to skills: https://support.google.com/gemini/answer/18560919?hl=en

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 25, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/claude/claude-skills/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
