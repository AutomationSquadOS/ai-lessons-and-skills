# What to keep out of AI

**Lesson page:** [automationsquad.ai/learn/ai-for-nurses/patient-privacy/](https://automationsquad.ai/learn/ai-for-nurses/patient-privacy/)  
**Course:** [AI for nurses](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to decide in a few seconds whether something is safe to put in an AI app.

**Have ready:** your employer's AI or privacy policy, if you can find it.

## The rule

**Nothing about a real patient goes into your own AI account.** Not the chart, not a photo, not "a 54-year-old who came in Tuesday". Paying for the app doesn't change that.

Patient information belongs only in a tool your employer has approved for it, used the way their policy says.

| App | Can it hold patient information? |
| --- | --- |
| ChatGPT Free, Go, Plus, Pro or Business | No. None is on OpenAI's list of HIPAA-eligible products |
| Claude Free, Pro, Max, Ultra or Team | No. Anthropic offers it on Enterprise only |
| Gemini on a personal account | No. Google says people read some chats and not to enter confidential information |
| A work version of any of these | Only if your employer signed the HIPAA agreement and approved it for this. Ask |

## Steps

1. **Ask "is there a real patient in this?".** Think about files and photos too. A picture of a monitor counts.
2. **If yes, stop.** Use the approved tool, or do it the usual way. Don't try to clean it up and paste it.
3. **If no, check for work secrets.** Staff names, schedules, incident reports and internal policies aren't patient data. Your employer may still say no.
4. **Not sure? Run it through the checker.** It is [on this page](https://automationsquad.ai/learn/ai-for-nurses/patient-privacy/#tool). It works in your browser and has no box to type details in.
5. **Get your employer's answer in writing.** Send the message below once. Save the reply.

## Prompt: A message to your manager or privacy office

This one is for a person, not an AI. Copy it into an email.

```text
Hi [name],

I'd like to use AI tools the right way at work. Could you help me with four quick questions?

1. Which AI tools are approved for staff nurses, if any?
2. Is any of them approved for patient information, and for which tasks?
3. May I use a personal AI account for general work with no patient or staff details, such as plain-language handouts?
4. Where is the policy, and who do I ask when I'm unsure?

Thank you,
[your name, unit]
```

## How to tell it worked

- You can name the AI tools your employer allows.
- You know who to ask when it isn't clear.
- You have never needed to "just change the name".

## If you get stuck

Can't find a policy? Treat that as a no for anything about patients, staff or incidents, and send the message above.

## More, when you need it

### Why isn't removing the name enough?

HIPAA's safe harbor method lists 18 kinds of detail to remove. They cover the patient, their relatives, their employer and people in their home. After that, you must also have no actual knowledge that what's left could identify the person.

That is work for your privacy office, not something to do between call lights. Use a made-up case.

- Names, and any place smaller than a state
- Dates such as birth, admission, discharge and death. A year alone is allowed
- Ages over 89
- Phone and fax numbers, email addresses, web addresses and IP addresses
- Social Security, medical record, health plan, account, license, vehicle and device numbers
- Fingerprints, voiceprints and full-face photos
- Any other number, code or detail that is unique to the person

### I already pasted something. What now?

Stop, and don't try to fix it alone. Tell your manager or privacy office what you entered, into which app and when. Ask them before you delete the chat, because they may need a record. They decide what happens next.

### What is ChatGPT for Clinicians? Can nurses get it?

It is a free OpenAI version for verified US physicians, nurse practitioners, physician assistants and pharmacists. Registered nurses weren't on the list when we checked on December 28, 2026. Even there, OpenAI says no patient information unless the right agreement is in place.

### What about AI that charts for me?

That is a different kind of tool. Your employer installs it and connects it to the patient record. Microsoft's Dragon Copilot for nurses is one example: it listens, then drafts flowsheet entries inside Epic's Rover app.

Microsoft's own page says the output is a draft, that you must get the patient's consent first, and that you are responsible for reviewing it before you file it.

### How do I practice without a patient?

Ask AI to invent one. Don't start from someone you cared for.

```text
Invent a patient for nursing practice. Do not base them on a real person or news story.
Setting: [type of unit]
Topic I want to practice: [topic]
Give me a first name, an age, a reason for being here, and a short set of made-up findings.
Write "MADE-UP PRACTICE CASE" at the top. Do not tell me what to do yet.
```

## Sources

- HHS: how to de-identify health information under HIPAA: https://www.hhs.gov/hipaa/for-professionals/privacy/special-topics/de-identification/index.html
- OpenAI: HIPAA-eligible products: https://help.openai.com/en/articles/20001069-hipaa-eligible-products-and-functionality
- OpenAI: ChatGPT for Clinicians: https://help.openai.com/en/articles/20001202-chatgpt-for-clinicians
- Anthropic: HIPAA-ready Enterprise plans: https://support.claude.com/en/articles/13296973-hipaa-ready-enterprise-plans
- Google: HIPAA and Google Workspace: https://knowledge.workspace.google.com/admin/compliance/hipaa-compliance-with-google-workspace-and-cloud-identity
- Microsoft: Dragon Copilot for nurses, questions and answers: https://support.microsoft.com/en-us/dragon-copilot/nurses/dragon-copilot-experience-for-nurses-faqs

This course was written with AI help, using Claude, which Anthropic makes. The facts come from official pages, named studies and the makers' help pages, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not patient care. Your training, your employer's policy and your state's rules come first.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from official pages, named studies and the makers' help pages, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not patient care. Your training, your employer's policy and your state's rules come first. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-nurses/patient-privacy/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
