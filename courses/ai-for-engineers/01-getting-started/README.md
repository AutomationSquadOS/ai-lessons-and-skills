# Get started with AI in engineering

**Lesson page:** [automationsquad.ai/learn/ai-for-engineers/getting-started/](https://automationsquad.ai/learn/ai-for-engineers/getting-started/)  
**Course:** [AI for engineers](../README.md), lesson 1

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to find out where it fails, on a problem you've already solved.

**Have ready:** a solved problem with no client data in it.

## Give it an exam you've already marked

Take a problem you worked by hand. Give it to AI and watch how it goes wrong. It often picks a sensible method, then slips on a unit, a sign or a table value. Now you know what to look for.

| Good job for AI | Keep it with you |
| --- | --- |
| List failure modes to think about | Decide which ones matter |
| Turn notes into a report | The finding |
| Draft a script to process test data | Check it on data you know |
| Explain a standard you're new to | The value you design to |

## Steps

1. **Pick a textbook-style problem.** Nothing from a live project.
2. **Send the request below.** In [ChatGPT](https://chatgpt.com), [Claude](https://claude.ai) or [Gemini](https://gemini.google.com).
3. **Mark it like a student's work.** Where's the first wrong line?
4. **Write down the kind of mistake.** Unit, assumption, table value or arithmetic. That's your checklist from now on.

## Prompt: Solve this, and show where you could be wrong

Use a problem you've already solved.

```text
Solve this problem step by step. [problem, with units]

Rules:
- List every assumption first, before any math
- Carry units on every line
- For any property, factor or table value, say "look this up" and name the kind of source. Then use a clearly marked stand-in value
- Do the arithmetic with code if you can, and show the code
- Finish with a rough check done a different way: a limit case, an energy balance, or an order-of-magnitude guess

Then tell me the three lines you're least sure of and why.
```

## How to tell it worked

- You found the first wrong line, or proved there isn't one.
- Units were on every line.
- You know its favorite mistake.

A real run by Claude on December 30, 2026, in ChatGPT with a practice problem. Shortened. We checked the sums.

```text
The problem: a 200 liter tank, 15 °C to 60 °C, a 3 kW heater, no heat lost.

Assumptions first: all the electricity becomes heat, the tank itself absorbs none, and the water is one even temperature.

Stand-in values, each marked "look this up":
- Density: 1.00 kg/L
- Specific heat: 4.18 kJ/(kg·K)

Mass = 1.00 kg/L x 200 L = 200 kg
Energy = 200 kg x 4.18 kJ/(kg·K) x 45 K = 37,620 kJ
Time = 37,620 kJ / 3 kJ/s = 12,540 s, or 3 hours 29 minutes

Rough check: the heater warms the tank about 13.5 K an hour, so about 3.3 hours. Close enough.

Least sure of: the density, the specific heat, and ignoring the tank's own heat.
```

## If you get stuck

It got it right? Change one thing that breaks the usual assumption, such as a thin wall made thick, and see if it notices.

## More, when you need it

### Can I seal work that AI helped with?

You can use the tool. You can't hand it the responsibility. In a 2024 case, the NSPE's ethics board looked at an engineer who sealed AI-made plans after a quick look. Dimensions were off and safety features were missing. The board said that using AI wasn't the problem. Failing to stay in responsible charge was.

### Do I have to tell the client?

The same case said there's no general duty to, unless the contract asks for it. The board still leaned toward openness when AI plays a big part. Getting the client's okay before their information goes into a tool is a separate matter, and there the answer was yes.

## Sources

- NSPE ethics case 24-2: AI in engineering practice: https://www.nspe.org/career-growth/ethics/board-ethical-review-cases/use-artificial-intelligence-engineering-practice
- ASCE: roadmap for AI (PDF): https://www.asce.org/-/media/asce-images-and-files/initiatives/documents/asce-ai-race.pdf

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the NSPE, ASCE and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not engineering. Your code, your standards, your client's contract and your licensing board win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the NSPE, ASCE and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not engineering. Your code, your standards, your client's contract and your licensing board win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-engineers/getting-started/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
