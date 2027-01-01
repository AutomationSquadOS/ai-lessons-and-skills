# Google AI Studio

**Lesson page:** [automationsquad.ai/learn/gemini/google-ai-studio/](https://automationsquad.ai/learn/gemini/google-ai-studio/)  
**Course:** [Gemini](../README.md), lesson 8

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to test Google's models side by side and build a small app without code.

**Have ready:** a personal Google account, and an age of 18 or over. No card is needed to start.

## Who it is for

Google AI Studio is for testing prompts, making small apps and getting an API key. If you want help with email and documents, use the Gemini app.

| Compare | Gemini app | Google AI Studio | Google Cloud platform |
| --- | --- | --- | --- |
| Best for | Email, research, everyday questions | Testing prompts, small apps, API keys | Company systems run by a technical team |
| You control | Your request | The model, its standing instructions, tools and code | Also logs, permissions and regions |
| Your Gmail and Drive | Can connect directly | Only through an app you build | Only through what your team builds |
| To pay | Monthly plan | By use, or a plan for higher limits | By use, through Google Cloud |

## Steps

1. **Sign in at aistudio.google.com.** Accept the terms. On a free US account, treat everything you enter as something a stranger may read.
2. **Open Build and paste the request below.** Answer its questions before it starts.
3. **Test it with a sum you did by hand.** With the placeholder rates, a 12 by 10 foot room, 8 feet high, two coats and one door should come to $744.
4. **Try to break it.** Leave boxes empty, type a minus number, and open it on a phone.
5. **Fix one thing per message.** Then keep a copy as a ZIP file.
6. **Publish only if you need to.** Eligible accounts can put up to 10 apps online free, at an address ending in .ai.studio.

## Prompt: Build a price calculator

The painting firm's prices are placeholders. Nobody using it runs up AI charges.

```text
Build a one-page web app that prices interior painting jobs for my staff.
Inputs: room length, width and height in feet, number of doors,
and one or two coats.
Rates I can edit at the top: price per square foot per coat, price per door,
and minimum job price. Start with 1.00, 40 and 250 as placeholders.
Wall area = 2 x (length + width) x height. Ignore openings.
Show every step of the sum, then the total.
If a size is blank, zero or negative, show a plain message and no total.
Zero doors is allowed.
Add a button that copies the quote as text.
Must work on a phone. Do not use the Gemini API. Do not store any data.
Before you build, list anything unclear and ask me.
```

## How to tell it worked

- The test room comes to 352 square feet and $744.
- A blank or negative size shows a message and no total.
- It works on a phone.

## If you get stuck

A model is missing? It needs a paid plan or key, or Google retired it.

## More, when you need it

### How do I compare models?

Open **Playground**, pick a model, paste standing instructions and run a past job. Then try the same request on a cheaper model. If you can't tell the answers apart, use the cheaper one.

```text
You help the office of a [type of business] in [town].
Your job: turn a customer's message into a short job summary.
Use only facts in the message. If something is missing, write "ask".
Never give a price, a date or a promise.
Answer in this order:
1. What they want, in one sentence
2. Address or area
3. When they want it
4. Up to three questions to ask them
Keep it under 100 words. Use plain English.
```

### Is it free?

| Way in | Price | What you get | What it doesn't cover |
| --- | --- | --- | --- |
| Free | $0 | A modest daily quota, including Helium and Hydrogen | Neon, Carbon and most image models |
| Google AI Pro | $19.99 a month | Higher daily limits, Neon, and $10 a month in API credits | Carbon. API use beyond the credits |
| Google AI Ultra | From $99.99 a month | The highest limits, Carbon, and $40 or $100 a month in API credits | API use beyond the credits |
| Paid API key | By use, usually $5 to start | The models on the price list, in AI Studio and in other software | A fixed monthly price |

### What does the API cost?

You pay for the text going in and the text coming out. The last column is 500 runs of 1,000 words in and 300 words out. Put in your own numbers in the [calculator](https://automationsquad.ai/learn/gemini/google-ai-studio/#tool).

| Model | Price in / out, per 1M tokens | Free tier | In AI Studio without a paid key | Your month |
| --- | --- | --- | --- | --- |
| Gemini 3.1 Flash-Lite | $0.25 / $1.50 | Yes | Free | $0.86 |
| Gemini 3.5 Flash-Lite | $0.30 / $2.50 | Yes | Free | $1.35 |
| Gemini Helium and Gemini 4 Hydrogen | $1.50 / $7.50 | Yes | Free | $4.50 |
| Gemini 3.8 Flash | $0.75 / $3.75 until December 31, then $1.50 / $7.50 | Yes | Free | $4.50 |
| Gemini 4 Neon | $3.00 / $15.00 | No | Google AI Pro or Ultra | $9.00 |
| Gemini 4 Carbon | $4.00 / $20.00 | No | Google AI Ultra | $12.00 |

### Does Google use what I type?

Our reading of Google's terms.

| Your situation | Used to improve Google's products? | May people read it to improve them? |
| --- | --- | --- |
| Free account in the US | Yes | Yes |
| Free account in the EEA, UK or Switzerland | No | No |
| Account with access to a project with active billing, using AI Studio | No | No |
| API key from a project with active billing | No | No |
| API key from a project without billing, outside those European countries | Yes | Yes |
| Workspace enterprise account, using AI Studio | No | No |
| Google AI Pro or Ultra, with no billing set up | The terms don't mention these plans. Assume yes | Assume yes |

### How do I keep an API key safe?

- Never put it in a web page, shared document, email or public code
- Use a separate project for each app, so each gets its own cap
- If it leaks, make a new key, switch your app to it and disable the old one

### How do I avoid a surprise bill?

Put in the minimum, leave auto-reload off and set a project cap. Do all three, because the cap alone has a delay.

| Brake | What it does | Where it leaks |
| --- | --- | --- |
| Prepaid credit | Every key stops when the balance hits $0 | Charges can run on for about 10 minutes. Auto-reload removes this brake |
| Project spend cap | Stops one project at your monthly figure | About 10 minutes late, and long jobs can overshoot. Google calls it experimental |
| Tier cap | Google pauses the whole account at $250 a month on Tier 1 | Far above what most small firms want to spend |
| 10-minute limit | Tier 1 is held to $10 in any 10 minutes | Slows a runaway bill and doesn't stop it |

### Share or publish an app?

If a public app uses Gemini, every visitor's request runs on your key.

| Compare | Share | Publish |
| --- | --- | --- |
| Who can open it | People you share it with | Anyone who has the address |
| Can they see the code? | Yes, and they can copy the app | Not described on Google's publish page |
| Can they see your key? | No | No, it stays on the server |
| Whose AI allowance is used? | Yours | Yours |

### Common errors

| What you see | What it means | What to do |
| --- | --- | --- |
| 401, unauthenticated | A brand-new key isn't active, or the key is wrong | Wait a minute and try again, then paste it afresh |
| 402, payment required | Prepaid credit has run out | Buy credit. You don't drop back to free automatically |
| 429, resource exhausted | You hit a request, token or 10-minute spending limit | Wait, slow down or use another model. Daily limits reset at midnight Pacific |
| It stopped, with credit left | A tier limit, or a billing account problem | Check the Billing page for a declined card or a reached cap |
| 403, access restricted, on a shared app | A privacy extension or a fault in the app | Turn the extension off for that page, or ask Build to fix the build issues |
| Create API key is grayed out | Your account lacks permission in that project | Ask your company's Google admin |
| Key marked Blocked | An old key without restrictions, unused for a long time | Create a new one |
| A model is missing | It needs a paid plan or key, or it was retired | Check the table above. Gemini 4 Argon left AI Studio on December 15 |

## Sources

- Google: Gemini API pricing: https://aistudio.google.com/docs/pricing
- Google: Gemini API billing: https://aistudio.google.com/docs/billing
- Google: Gemini API rate limits: https://aistudio.google.com/docs/rate-limits
- Google: Gemini API Additional Terms of Service: https://aistudio.google.com/docs/terms
- Google: using Gemini API keys: https://aistudio.google.com/docs/api-key
- Google: AI plans in AI Studio: https://aistudio.google.com/docs/google-ai-plans
- Google: build apps in AI Studio: https://aistudio.google.com/docs/aistudio-build-mode
- Google: publish your app: https://aistudio.google.com/docs/aistudio-deploying
- Google: Gemini Developer API and Gemini platform: https://aistudio.google.com/docs/migrate-to-cloud
- Google: AI plans and prices: https://one.google.com/about/google-ai-plans/
- Uncover AI: how to use Google AI Studio: https://uncoverai.co/guides/google-ai-studio/
- Javier Sáez Hurtado: Google AI Studio lesson: https://javiersaezhurtado.com/en/guide/google-ai-studio/
- Google developer forum: tire shop bill (title only): https://discuss.ai.google.dev/t/unrestricted-api-key-ai-studio-silently-enabled-gemini-14k-bill-on-a-small-family-brazilian-tire-shop/170943
- Google developer forum: exported app key (title only): https://discuss.ai.google.dev/t/ai-studio-build-apps-export-silently-inlines-os-level-gemini-api-key-into-the-client-bundle-loadenv-with-empty-prefix-usd-4-010-in-unauthorized-charges/188776

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/gemini/google-ai-studio/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
