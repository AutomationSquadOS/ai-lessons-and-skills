# Your shop, job by job

**Lesson page:** [automationsquad.ai/learn/ai-for-manufacturing/getting-started/](https://automationsquad.ai/learn/ai-for-manufacturing/getting-started/)  
**Course:** [AI for manufacturing](../README.md), lesson 1

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to see every job in your shop and pick the one AI should help with first.

**Have ready:** a rough idea of what kept you late last week.

## You don't need a smart factory

Most articles about AI in manufacturing are written for plants with a data team. You've got eight people and a quote due at four. Start with the words: quotes, instructions, reports and emails. That needs no sensors and no new machine.

| The job | What AI is good for | Where to go |
| --- | --- | --- |
| Read a request for quote | Finding what's missing before you price it | [RFQs](https://automationsquad.ai/learn/ai-for-manufacturing/rfq-review/) |
| Price the job | Costs you forgot. Use the calculator for sums | [Job quotes](https://automationsquad.ai/learn/ai-for-manufacturing/job-quote/) |
| Show people how | Turning a spoken walk-through into steps | [Work instructions](https://automationsquad.ai/learn/ai-for-manufacturing/work-instructions/) |
| Deal with a bad part | Asking the next "why", and tidy reports | [Root cause](https://automationsquad.ai/learn/ai-for-manufacturing/root-cause/) |
| Find lost hours | Sorting stop reasons | [OEE](https://automationsquad.ai/learn/ai-for-manufacturing/oee/) |
| Keep machines running | A checklist from the manual | [Maintenance](https://automationsquad.ai/learn/ai-for-manufacturing/maintenance/) |
| Win new customers | One page that says what you make | [Capability statement](https://automationsquad.ai/learn/ai-for-manufacturing/capability-statement/) |
| Check a calculation or a spec | A second look, never the answer | [AI for engineers](https://automationsquad.ai/learn/ai-for-engineers/) |
| Invoices and order updates | Not much. Use plain automation | [Invoicing](https://automationsquad.ai/tasks/finance/) |

## Steps

1. **Send the request below.** In [ChatGPT](https://chatgpt.com), [Claude](https://claude.ai) or [Gemini](https://gemini.google.com).
2. **Answer one question at a time.** No customer names and no part numbers.
3. **Pick one job.** Something you do every week and can check yourself.
4. **Open that lesson.** Leave the others until this one works.

## Prompt: Find our first job for AI

It asks. You answer.

```text
I run a small manufacturing shop. What we make: [plain words, no customer names]. People: [number]. Machines: [rough list]. How jobs come in: [repeat orders, quotes, our own products].

Help me find the first job to do with AI. Ask me one question at a time, up to seven, and wait for each answer. Cover: quoting, work instructions, bad parts, downtime, maintenance, supplier and customer emails, and training new people.

Then make a table: the job, how often we do it, what happens if it's wrong, and how I'd check AI's work.

Pick ONE to start with and say why. Leave out anything that sets a machine, releases a part or tells someone a machine is safe. If a job follows the same rule every time, such as sending an invoice, tell me to use plain automation instead.

Don't name products to buy, and don't guess how much we'd save.
```

## How to tell it worked

- You have one job, not five.
- You know who checks the result.
- No customer's name was typed.

An example written by Automation Squad, not a real result:

```text
Start with: work instructions for the deburr bench.

Why: you said only one person knows it well and he retires in June. He can check every step.

Not AI: setting speeds and feeds. Keep that with your setup people and the tool maker's data.

Not AI: order confirmations. They follow the same rule every time.

Later: quotes. Put three old jobs through the calculator first.
```

## If you get stuck

Nobody has time? Pick the question people walk across the floor to ask you every day. Write that one down first.

## More, when you need it

### Is there free help for small manufacturers?

Yes. In the US, the Manufacturing Extension Partnership has centers across the country and in Puerto Rico for small and medium-sized manufacturers. Some services cost money, so ask. [Find the one near you](https://www.nist.gov/mep/centers/map).

### What about cameras that spot bad parts?

That's a real kind of AI, and it's a bigger project: a camera, good light, and lots of pictures of good and bad parts. Get your bad-part records in order first. You'll need them to know if the camera is right.

### Can AI write our G-code?

Don't run what a chatbot writes. It can't see your fixture, your tool or your clamps, and a wrong line can wreck a machine or hurt someone. Keep programs in your CAM software, with a dry run by someone who knows the machine.

## Sources

- NIST: the MEP National Network: https://www.nist.gov/mep/mep-national-network

This course was written with AI help, using Claude, which Anthropic makes. The facts come from OSHA, the Bureau of Labor Statistics, ASQ, NIST, the federal rules and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and parts in them are invented, and the prompts have not been run. It isn't legal, export or safety advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from OSHA, the Bureau of Labor Statistics, ASQ, NIST, the federal rules and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and parts in them are invented, and the prompts have not been run. It isn't legal, export or safety advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-manufacturing/getting-started/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
