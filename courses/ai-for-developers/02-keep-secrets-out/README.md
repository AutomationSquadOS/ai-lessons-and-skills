# Keep secrets out

**Lesson page:** [automationsquad.ai/learn/ai-for-developers/keep-secrets-out/](https://automationsquad.ai/learn/ai-for-developers/keep-secrets-out/)  
**Course:** [AI for software developers](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to catch a key or password before it goes into a chat or a commit.

**Have ready:** a log or a config file you were about to paste.

## A pasted key is a spent key

GitGuardian counted 28.65 million new secrets in public GitHub code in 2025. Commits made with help from Claude Code leaked at about twice the usual rate. If a real key gets out, deleting the message isn't enough. Replace the key.

## Steps

1. **Run it through the checker.** It's [on this page](https://automationsquad.ai/learn/ai-for-developers/keep-secrets-out/#tool). It works in your browser and sends nothing.
2. **Move secrets out of the code.** Use environment variables or a secrets manager. Put `.env` in `.gitignore`.
3. **Turn on push protection.** GitHub can block a push that holds a known kind of key.
4. **Check your training setting.** On personal plans, [Claude](https://claude.ai/settings/data-privacy-controls) and [GitHub Copilot](https://github.com/settings/copilot) each have a switch.

## Prompt: Give me a safe example instead

Describe the shape. Leave the data at home.

```text
I need help with a [log / config / payload] that I can't share. Build a fake one with the same shape so we can work on that.

Format: [such as JSON lines]
Fields: [name, type, what it looks like]
What goes wrong: [the error, with hosts and IDs taken out]

Make 10 records. Use example.com, names like user_1, and keys that say FAKE.
Include one record that would trigger my problem, and tell me which.

Then show how to pull the same fields from my real file on my own machine, and hide anything that looks like a key, a token, an email or a card number.
```

## How to tell it worked

- The checker found nothing, and you looked too.
- The same bug shows up in the fake data.
- You know your plan's training setting.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened from ten records and a script. We didn't run the script. Read it before you do.

```text
{"ts":"2026-12-29T10:05:00Z","user_id":"user_6","event":"purchase","amount_cents":799,"api_key":"FAKE_KEY_006"}
{"ts":"2026-12-29T10:06:00Z","user_id":"user_7","event":"purchase","amount_cents":"N/A","api_key":"FAKE_KEY_007"}
{"ts":"2026-12-29T10:07:00Z","user_id":"user_8","event":"purchase","amount_cents":1500,"api_key":"FAKE_KEY_008"}

The problem record is line 7. The line is valid JSON, but "N/A" can't become a whole number.

For your real file, it wrote a script that runs on your own machine:
- Names become user_1, user_2 and so on
- Every API key becomes FAKE_REDACTED
- Any field it doesn't know is thrown away
- Your original file isn't changed
```

## If you get stuck

Already pasted a real key? Replace it now, then check its log for use you don't recognize.

## More, when you need it

### Is it okay to paste work code?

Ask. Many companies allow one approved tool and nothing else. Business plans usually come with a promise not to train on your code. Personal plans often use a setting that you control. Customer data stays out either way.

### Can an agent read my .env file?

If the tool can read your folder, it may read that file. Block it in the tool's permission settings, keep real production keys off your laptop, and give the agent test keys that can't do much harm.

## Sources

- GitGuardian: secrets report, March 2026: https://blog.gitguardian.com/the-state-of-secrets-sprawl-2026/
- Claude Code: how your data is used: https://code.claude.com/docs/en/data-usage
- GitHub: Copilot data policy, from April 24, 2026: https://github.blog/news-insights/company-news/updates-to-github-copilot-interaction-data-usage-policy/

This course was written with AI help, using Claude, which Anthropic makes. Anthropic also makes Claude Code, so weigh our links to it with that in mind. The facts come from Stack Overflow, Veracode, GitGuardian, GitHub, Anthropic and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Your company's security rules win.

---

This course was written with AI help, using Claude, which Anthropic makes. Anthropic also makes Claude Code, so weigh our links to it with that in mind. The facts come from Stack Overflow, Veracode, GitGuardian, GitHub, Anthropic and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Your company's security rules win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-developers/keep-secrets-out/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
