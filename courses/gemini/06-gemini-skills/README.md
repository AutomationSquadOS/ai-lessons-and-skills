# Gemini skills, the new Gems

**Lesson page:** [automationsquad.ai/learn/gemini/gemini-skills/](https://automationsquad.ai/learn/gemini/gemini-skills/)  
**Course:** [Gemini](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to save the way you like a job done, and use it in any Gemini chat.

**Have ready:** a personal Google account, age 18 or older, and a job you explain to Gemini again and again.

## What a skill is

A skill is a short set of saved instructions, with files if you need them. Gems were used one at a time. Skills work in any chat, and Gemini can pick one by itself.

- **Make one when** you keep pasting the same prompt or fixing the same format
- **Skip it when** the job happens once, or the steps keep changing
- **Limits:** as many as you like, 100 switched on at a time, 100 MB of files in each
- **Work and school accounts:** they still have Gems. Google says skills reach them in 2027

## Steps

1. **Open Skills.** On a computer, go to [gemini.google.com](https://gemini.google.com) and click **Customize**, then **Skills**. It may be under **More**.
2. **Choose Create, then Create with Gemini.** Or paste the prompt below into any chat. Gemini writes the skill and saves it.
3. **Fix the description.** Gemini reads only the name and description to decide if a skill fits. Start its second sentence with "Use when".
4. **Run it on a job you know.** Type **/** in a chat and pick the skill. On newer versions it is **@**.
5. **Correct the skill, not the answer.** Open it, choose **More**, then **Edit with Gemini**, and say what went wrong.

## Prompt: Turn a job you repeat into a skill

Have one good past result ready to paste.

```text
Create a skill for a job I repeat: [answering online reviews].
Ask me up to four questions first, one at a time.
Then write the skill with:
- a name that starts with a verb, in lowercase with hyphens
- a description that says what it does and starts its second sentence with "Use when"
- the steps, in under 200 words
- a "common mistakes" list
- what to do when a fact is missing: stop and ask me, never guess

Here is one good result to learn from:
[paste it here]
```

## How to tell it worked

- The skill is listed on your Skills page and switched on.
- In a new chat it follows your format without being told.
- When you leave out a fact, it asks.

An example written by Automation Squad, not a real result:

```text
name: answer-online-reviews
description: Writes short, polite replies to customer reviews. Use when the user pastes a review and wants an answer.

Steps: thank them by first name, answer the one thing they raised, offer a next step. Under 60 words.
Common mistakes: offering a refund, copying the complaint back, using exclamation marks.
Missing order date: ask for it.
```

## If you get stuck

Gemini ignores your skill? The description is too vague. Name the situation in it, or call the skill yourself with **/** or **@**.

## More, when you need it

### Where did my Gems go?

On adult personal accounts they became skills, and Google removed the old Gems on December 17, 2026. Look on the Skills page. Audio, video, zip and old .doc, .xls and .ppt files did not move, so add your own copies in a format it takes. A Gem someone shared with you waits under **All** until you accept it.

### Can I bring over a skill from Claude?

Yes, on the web or in the Mac app. Both use a file called SKILL.md. Open the skill first and read what it tells the AI to do, above all when a stranger wrote it.

- Claude gives you a file ending in .skill. Change the ending to .zip and unpack it
- SKILL.md must sit in the main folder, not in a folder inside it
- Remove files Gemini refuses, such as .ts, .sql, audio and video
- Scripts that need the internet won't run
- On the Skills page choose **Create**, then **Upload**

### How do I stop a skill from popping up?

Open it, choose **More**, then **Deactivate**. It stays on your page for later. If you call it by name while it is off, Gemini asks whether to turn it back on.

### Can I share one?

Yes, from its page: **More**, **Share skill**. A **Viewer** can use it and read everything in it, files included. An **Editor** can change it. If you delete a skill you own, it disappears for everyone. Check the files for prices and names first.

### Skill, schedule or notebook?

- Skill: how to do a job
- [Schedule](https://automationsquad.ai/learn/gemini/scheduled-actions/): when to do it
- [Notebook](https://automationsquad.ai/learn/gemini/notebooklm/): a pile of sources to ask questions about

### What don't skills do yet?

Google says they don't work with Canvas, Deep Research, Guided Learning, or making videos and music. Skills also can't use your connected apps while **Keep Activity** is off.

### What makes a good one?

Google's advice is to write a cheat sheet, not a manual. Give an example of the finished thing. Be strict where a small change is a mistake, as with numbers, and loose where you want ideas.

```text
Read my skill below and make it better.
Cut anything you would do well without being told.
Mark each rule that is vague and suggest a sharper one.
Write three test requests: one normal, one with a missing fact, and one where the skill should NOT be used.
Show me the changes before you save anything.

[paste the skill here]
```

## Sources

- Google: Create and manage skills: https://support.google.com/gemini/answer/17094296
- Google: Write effective skills: https://support.google.com/gemini/answer/17102773
- Google: From Gems to skills: https://support.google.com/gemini/answer/18560919
- Google: Transfer skills from other platforms: https://support.google.com/gemini/answer/18977944

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/gemini/gemini-skills/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
