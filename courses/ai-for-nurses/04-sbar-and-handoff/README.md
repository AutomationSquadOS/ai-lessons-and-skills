# Practice SBAR and shift handoff

**Lesson page:** [automationsquad.ai/learn/ai-for-nurses/sbar-and-handoff/](https://automationsquad.ai/learn/ai-for-nurses/sbar-and-handoff/)  
**Course:** [AI for nurses](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to rehearse a hard call or a handoff out loud, and take a blank form with you.

**Have ready:** five quiet minutes. Voice mode helps, because the real thing is spoken.

## Practice with AI. Do the real one yourself.

AI makes a patient practice partner. It can play the provider who interrupts or the nurse who takes over. Use a made-up patient every time. AHRQ calls SBAR a "menu" and "not a fixed script", so say it your own way.

| SBAR | What you say |
| --- | --- |
| Situation | Who you are, which patient, what is happening now |
| Background | The history that matters for this call |
| Assessment | What you found, and what you think the problem is |
| Recommendation or request | What you need and by when. Then repeat back what you agreed |

## Steps

1. **Print a blank form.** Get the [SBAR form](https://automationsquad.ai/learn-files/ai-for-nurses/sbar-blank-form.pdf) or the [I-PASS form](https://automationsquad.ai/learn-files/ai-for-nurses/ipass-blank-form.pdf). Each is one page.
2. **Start the practice call.** Paste the request below. It invents a patient, then waits for you.
3. **Say it out loud.** Use voice mode, or speak first and type after. Aim for under a minute.
4. **Read the feedback.** Keep what matches your training. Ignore anything about treatment.
5. **Go again, harder.** Say "This time interrupt me" or "You are busy and want to hang up".

## Prompt: Rehearse an SBAR call

It asks for a made-up patient. Don't swap in a real one.

```text
Help me practice an SBAR phone call. I am a nurse on a [type of unit].

1. Invent a patient. Do not base them on anyone real. Give me a short set of findings that would make a nurse pick up the phone. Label it MADE-UP PRACTICE CASE.
2. Wait for me to give my SBAR.
3. Reply as a busy provider on the phone. Ask one or two short questions.
4. After the call, step out of the role. Tell me which of the four parts was clear, which was missing, and one way to say it in fewer words.

Comment on how I communicated, not on treatment. Do not give medical advice.
```

## How to tell it worked

- You got to the point in the first two sentences.
- You asked for something specific, with a time.
- You repeated back what was agreed.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. This is its first reply, shortened. The patient is invented. It then waits for your SBAR.

```text
MADE-UP PRACTICE CASE

68-year-old, medical-surgical unit. Admitted yesterday with pneumonia. On 2 L oxygen.

Earlier, then now:
- Blood pressure: 124/76, now 92/58
- Heart rate: 86, now 118
- Breathing rate: 18, now 26
- Oxygen level: 96%, now 91%
- Newly confused. Skin warm and clammy. Reports feeling weak.
- All of this in the past 30 minutes.

Provider: "Hello, this is Dr. Morgan. I'm in the middle of rounds. What's going on?"
```

## If you get stuck

It keeps coaching you on treatment? Say "Only comment on how clearly I spoke".

## More, when you need it

### Can AI write my real handoff or SBAR?

Not in your own account. A handoff is full of patient information. Some hospitals have an approved tool that drafts one from the record. If yours does, read every line against the chart before you use it.

### What does I-PASS stand for?

It is a handoff order that ends with the other person repeating it back.

| Letter | Part | What goes there |
| --- | --- | --- |
| I | Illness severity | Stable, watcher or unstable |
| P | Patient summary | Why they are here, what has happened, the plan |
| A | Action list | What to do, by when, and who does it |
| S | Situation awareness and contingency planning | What might happen, and what to do if it does |
| S | Synthesis by receiver | They sum it up, ask questions and repeat the key actions |

### Practice taking a handoff

Listening is half of it. This one makes you spot what was left out.

```text
Play an outgoing nurse giving me an I-PASS handoff on a made-up patient. Do not base them on anyone real.
Leave out two important things on purpose. Do not tell me you did.
Wait for my questions and my summary.
Then tell me the two things you left out and whether I caught them.
Comment on communication only, not treatment.
```

### Practice a hard conversation

Speaking up to a senior colleague, or facing an upset relative, is worth rehearsing too.

```text
Role-play a hard conversation with me. I am a nurse. You are [an upset family member / a senior colleague who brushed off my concern].
The situation is made up: [one sentence, no real details].
Stay in character for five turns. Be realistic, not cruel.
Then tell me one thing I said that helped and one I could say better.
```

## Sources

- AHRQ TeamSTEPPS: SBAR: https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/sbar.html
- AHRQ TeamSTEPPS: I-PASS: https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/ipass.html

This course was written with AI help, using Claude, which Anthropic makes. The facts come from official pages, named studies and the makers' help pages, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not patient care. Your training, your employer's policy and your state's rules come first.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from official pages, named studies and the makers' help pages, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not patient care. Your training, your employer's policy and your state's rules come first. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-nurses/sbar-and-handoff/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
