# Get an API key from OpenAI, Claude or Gemini

**Lesson page:** [automationsquad.ai/learn/ai-agents/get-an-api-key/](https://automationsquad.ai/learn/ai-agents/get-an-api-key/)  
**Course:** [AI agents](../README.md), lesson 9

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to get an API key, cap what it can spend and keep it secret.

**Have ready:** a reason to have one. You need a key only when another app or your own code must use the AI. Chatting never needs one.

## Where each key is made

An API key is a long password that lets another program use an AI model and sends you the bill. Gemini is the one you can try without paying.

| Maker | Where to make it | Free to try? | How you pay |
| --- | --- | --- | --- |
| OpenAI | [API keys page](https://platform.openai.com/api-keys) | Only with credits from a Pro or Business plan | By use, apart from ChatGPT |
| Anthropic (Claude) | [Claude Console](https://platform.claude.com) | Only with credits from Max, Ultra or Team | Credits bought first |
| Google (Gemini) | [Google AI Studio](https://aistudio.google.com/apikey) | Yes, on some models, with limits | Free, then at least $5 up front |

## Steps

1. **Check that you need one.** Many apps have a **Sign in with** button now. It is simpler and there is no key to leak.
2. **Open the maker's page from the table.** Sign in. OpenAI asks for a mobile number the first time, to verify you.
3. **Make one key for each app.** Name it after the app, such as "invoice-tool". You can then switch off one without breaking the others.
4. **Copy it straight into a safe place.** Use a password manager or the app's own key box. You may not be able to see it again.
5. **Set a spending limit first.** Do it before you paste the key anywhere. The table below has the setting for each maker.
6. **Send one small test.** Then open the usage page and see what it cost.

## Prompt: Find out if you need a key, and what it may cost

Paste it into any assistant. Don't paste a key into a chat.

```text
I want to use [app or idea] with an AI model.
It will handle about [number] requests a day. Each one is about [number] words in and [number] words out.
First tell me whether I need an API key, or whether the app can sign in with an AI plan I already pay for: [plan].
If I need a key, look up today's prices on the maker's own pricing page. Show the monthly sum step by step, with a link.
If you can't open the page, say so. Don't guess a price.
```

## How to tell it worked

- The app answers a small test.
- The usage page shows that test.
- A limit or an alert is switched on.

## If you get stuck

The key is right but you get an error? Check for credit first. A new account often has none, and a paid chat plan doesn't always add any.

## More, when you need it

### How do I cap the bill?

| Maker | The setting |
| --- | --- |
| OpenAI | A **hard spend limit** stops requests at your amount. A **spend alert** only sends a message. The stop isn't instant, so a little more can get through |
| Claude | Leave **auto-reload** off. When the credits run out, requests stop |
| Gemini | Stay on the free tier, or prepay a small amount. AI Studio also has a spend cap for each project, marked experimental |

### Does my paid plan include API use?

You have to claim it in the billing settings, and the plan must be at least seven days old. What you don't use is gone at the end of the billing period. ChatGPT Plus and Claude Pro aren't on these lists. Google AI Pro has a small credit with its own rules, covered in [Google AI Studio](https://automationsquad.ai/learn/gemini/google-ai-studio/).

| Plan | API credit a month |
| --- | --- |
| ChatGPT Pro | $100, $200 or $500, the same as the plan's price |
| ChatGPT Business | $20 for a Standard seat, $100 for a Premium seat, up to $500 for the whole workspace |
| Claude Max | $100 |
| Claude Ultra | $200 |
| Claude Team | $20 for a Standard seat, $100 for a Premium seat, up to $500 in all |

### Where should a key never go?

- In a chat, an email or a screenshot
- In a public GitHub repository
- In the code of a web page or phone app, where any visitor can read it
- In a shared sheet or document

### I leaked a key. What now?

Delete it on the maker's key page at once, make a new one and put it in the app. Then look at the usage page for anything you didn't send.

### How do I use the key with an automation?

Tools such as Zapier, Make and n8n have a connection box for it. Paste the key there and nowhere else. See what you can build in [our automations](https://automationsquad.ai/automations/), or [plan a small agent](https://automationsquad.ai/learn/ai-agents/build-your-own/).

### Do Claude credits run out?

Credits you buy expire one year after the purchase, and Anthropic doesn't refund them. Gemini's prepaid credits last 12 months. Buy a small amount first.

## Sources

- OpenAI: API quickstart: https://developers.openai.com/api/docs/quickstart
- OpenAI: API credits with a ChatGPT plan: https://developers.openai.com/api/docs/guides/chatgpt-api-credits
- OpenAI: Spend limits: https://developers.openai.com/api/docs/guides/spend-limits
- Anthropic: Access the Claude API: https://support.claude.com/en/articles/8114521-how-can-i-access-the-claude-api
- Anthropic: Pay for API usage: https://support.claude.com/en/articles/8977456-how-do-i-pay-for-my-claude-api-usage
- Anthropic: Monthly API credits: https://support.claude.com/en/articles/17154008-monthly-api-credits-for-max-ultra-and-team-plans
- Google: Gemini API keys: https://ai.google.dev/gemini-api/docs/api-key
- Google: Gemini API billing: https://ai.google.dev/gemini-api/docs/billing

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-agents/get-an-api-key/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
