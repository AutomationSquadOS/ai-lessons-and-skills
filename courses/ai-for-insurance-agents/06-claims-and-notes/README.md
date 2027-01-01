# Claims help and call notes

**Lesson page:** [automationsquad.ai/learn/ai-for-insurance-agents/claims-and-notes/](https://automationsquad.ai/learn/ai-for-insurance-agents/claims-and-notes/)  
**Course:** [AI for insurance agents](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to help someone on a bad day, and leave a record that protects you both.

**Have ready:** your carriers' claim numbers, and your last call notes.

## Kind, quick and no promises

Someone's kitchen is under water. They need to know what to do in the next hour, not a paragraph on policy. Tell them who to call, what to keep and what happens next. The adjuster decides the claim.

## Steps

1. **Safety first.** Is everyone okay? Is the water or the power off?
2. **Give them the claim number.** Yours should be saved and checked, not looked up by AI.
3. **Send a what-to-gather list.** Make one for each kind of loss with the request below.
4. **Write your notes right away.** Who called, when, what they said and what you said.

## Prompt: What to do in the first hour

By kind of loss. Nothing about a client.

```text
Write a one-screen message to send a client right after a [kitchen water leak / car crash / break-in]. Kind, short, no jargon.

Include:
1. One line that shows we care
2. Safety first: when to leave, when to call 911
3. Stop more damage if it's safe, and keep receipts
4. Take photos before throwing anything away
5. Report it to: [carrier and phone]. What they'll ask for
6. When they'll hear from me: [time]

Rules: don't say it's covered or not covered. Don't guess how long it'll take or how much they'll get. Don't tell them what to say. Under 150 words.

Mark anything I should check with the carrier first.
```

## How to tell it worked

- Someone shaking could follow it.
- It promises nothing.
- Your notes were written the same day.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. The carrier and phone stay blank for you to fill in.

```text
I'm so sorry you're dealing with this. We're here to help you through it.

Stay safe: Leave if there's an electrical hazard or the area feels unsafe. Call 911 if anyone is injured or in immediate danger.

Prevent further damage: If safe, shut off the water and move belongings to a dry area. Keep receipts for emergency repairs and cleanup.

Take photos: Photograph the damage and belongings before moving or throwing anything away.

Report the leak: Call [carrier and phone]. They'll typically ask for your policy number, contact information, when the leak happened and what was damaged.

I'll follow up with you tomorrow by noon.

Check with the carrier first: the claims phone number, reporting requirements, and any rules about emergency repairs or disposal of damaged items.
```

## If you get stuck

They're asking "will they pay?" Say: "I don't decide that and I won't guess. Let's get it reported, and I'll stay on it with you."

## More, when you need it

### Turn my scribbles into call notes

Take names out first, or use your approved tool.

```text
Turn these into clean call notes for an insurance file. Use only what I wrote.
Format: date and time, who called (role only), what they asked, what I told them, what I offered, what they decided, what I'll do and by when.
Facts only. Mark anything unclear as [CHECK]. Don't add coverage opinions.

[paste]
```

### Should AI record my client calls?

Only in a tool your agency approved, and only when everyone knows. Some states want everyone's consent. Read the summary every time, because a wrong line in the file is worse than no line.

### Help a client understand a denial letter

Explain the words and the next step. Don't argue the claim for them unless your carrier and your lawyer agree that you may. They can ask the carrier for the policy wording, ask for a review and contact the state insurance department.

## Sources

- NAIC: find your state insurance department: https://content.naic.org/state-insurance-departments
- Justia: recording calls and conversations, 50-state survey: https://justia.com/50-state-surveys/recording-phone-calls-and-conversations

This course was written with AI help, using Claude, which Anthropic makes. The facts come from insurance trade groups, an errors and omissions insurer, regulators and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal, compliance or insurance advice. The policy wording, your carrier and your state's rules win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from insurance trade groups, an errors and omissions insurer, regulators and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal, compliance or insurance advice. The policy wording, your carrier and your state's rules win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-insurance-agents/claims-and-notes/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
