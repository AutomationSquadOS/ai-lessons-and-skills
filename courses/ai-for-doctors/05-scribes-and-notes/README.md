# AI scribes and your note

**Lesson page:** [automationsquad.ai/learn/ai-for-doctors/scribes-and-notes/](https://automationsquad.ai/learn/ai-for-doctors/scribes-and-notes/)  
**Course:** [AI for doctors](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to check an AI note in one pass before you sign it.

**Have ready:** your scribe tool, if you have one, or a demo.

## It's a draft until you sign it

A scribe can leave out a "no", swap left and right, or write an exam you didn't do. It reads smoothly either way. Your signature says that it's true. So check the spots where a small slip matters most.

| Look at | Why |
| --- | --- |
| "No", "denies" and "not" | One lost word flips the meaning |
| Medicines and doses | Sound-alike names |
| Left and right | Easy to swap |
| The exam | Did you do all of that? |
| The plan | Is it what you said, or what's usual? |

## Steps

1. **Use only the tool your clinic approved.** Never a phone app you found yourself.
2. **Tell the patient and ask.** Before it starts. They can say no.
3. **Read the note while you still remember.** Same visit, same day.
4. **Track what it gets wrong.** Use the [check sheet](https://automationsquad.ai/learn-files/ai-for-doctors/ai-note-check.csv) for 20 notes, with no patient names. Patterns show up fast.

## Prompt: Tell the patient about the scribe

Say it out loud. Change it to fit your clinic's rules.

```text
"Before we start: I use a tool that listens and writes a first draft of my notes, so I can look at you and not the screen.

I read and fix the note myself before it goes in your chart.

[How long the recording is kept, in one line. Get this from your clinic.]

You can say no, now or partway through, and nothing changes about your care. Is that okay with you?"

If they say no: "No problem." Then turn it off where they can see.
```

## How to tell it worked

- The patient had a real chance to say no.
- You caught an error before you signed.
- Your sheet shows which errors repeat.

## If you get stuck

Fixing takes longer than writing? Tell whoever runs the tool, and bring the sheet. That's what it's for.

## More, when you need it

### What should we ask before buying one?

Will they sign the agreement? How long is the audio kept, and can we turn that off? Is our data used to train anything? What does it do with accents, kids or two people talking? Who pays if a note is wrong? And can we try it on 50 visits before we sign?

### Can I paste a transcript into ChatGPT and get a note?

No. A visit transcript is patient information. It belongs only in a tool your clinic approved for that.

## Sources

- APA: what to look for in an AI scribe: https://www.apa.org/topics/artificial-intelligence-machine-learning/evaluating-ai-scribes
- AMA: physician survey on AI, March 2026: https://www.ama-assn.org/press-center/ama-press-releases/ama-ai-usage-among-doctors-doubles-confidence-technology-grows

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the AMA, HHS, AHRQ, OpenAI and the sources listed at the end of each lesson. No doctor reviewed it. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not medicine. Nothing here is advice about diagnosis or treatment. Your clinic's policy, your state's law and your own judgment win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the AMA, HHS, AHRQ, OpenAI and the sources listed at the end of each lesson. No doctor reviewed it. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not medicine. Nothing here is advice about diagnosis or treatment. Your clinic's policy, your state's law and your own judgment win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-doctors/scribes-and-notes/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
