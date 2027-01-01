# Tests that can fail

**Lesson page:** [automationsquad.ai/learn/ai-for-developers/tests/](https://automationsquad.ai/learn/ai-for-developers/tests/)  
**Course:** [AI for software developers](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to get useful tests, and spot the ones that prove nothing.

**Have ready:** one function with some rules in it.

## If it can't fail, it isn't a test

AI likes to read your code and write tests that agree with it, bugs included. So give it the rules, not the code. Then break the code on purpose. Does a test go red? No? Delete that test.

## Steps

1. **Write the rules in plain words.** "Orders over $50 ship free. Exactly $50 does not."
2. **Send the request below.** Without the code.
3. **Pick the cases that matter.** Ten good ones beat sixty.
4. **Break it.** Turn a `>` into a `>=`. A test should catch it.

## Prompt: Tests from the rules, not the code

Don't show it the function.

```text
Write tests for a function from its rules. I'm not showing you the code on purpose.

Name and inputs: [signature]
Rules: [plain sentences]
Test tool: [such as pytest or Vitest]

First, a table of cases: input, expected result, and which rule it checks. Include:
- Both sides of every limit, and the limit itself
- Empty, missing, huge and wrong type
- Two rules that apply at once

Mark any case where my rules don't say what should happen. Don't guess.

Wait for my OK. Then write the tests, one idea in each, named so a failure explains itself. No mocks unless I ask.
```

## How to tell it worked

- It found a case your rules didn't cover.
- A small break in the code turns a test red.
- You can read a test's name and know what broke.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We left gaps in the shipping rules on purpose. It listed them and waited for our OK before writing any test code.

```text
Clear cases (4 of 14)
- 49.99, US, not a member: $5
- 50, US, not a member: $0
- 49.99, US, member: $3
- 50, Canada, member: $10

Undefined (4 of 24)
- 50, US, member: free shipping plus a member discount
- 100, Mexico: unsupported country
- -0.01, US: negative order total
- "50", US: a string instead of a number

Decisions needed
- Free shipping and membership: does shipping remain $0, or does it become -$2?
- Invalid inputs: reject, coerce, or use defaults?

I'll wait for your OK before writing any Vitest code.
```

## If you get stuck

An agent changed the test to make it pass? Undo it. Tell it: "The tests are right. Don't edit them. Fix the code."

## More, when you need it

### Add tests to old code nobody understands

First pin down what it does today, right or wrong.

```text
This code has no tests, and I need to change it. [paste]
Write tests that record what it does today, odd parts included. Don't fix anything.
Label each one "intended" or "looks like a bug, check". List inputs you couldn't cover and why.
```

### How much coverage is enough?

Coverage tells you which lines ran, not whether anything was checked. Look at the money, the permissions and the data you can't get back. Test those hard. A settings page can wait.

## Sources

- Veracode: AI code security report, July 2026: https://www.veracode.com/blog/2026-genai-code-security-report-ai-risk

This course was written with AI help, using Claude, which Anthropic makes. Anthropic also makes Claude Code, so weigh our links to it with that in mind. The facts come from Stack Overflow, Veracode, GitGuardian, GitHub, Anthropic and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Your company's security rules win.

---

This course was written with AI help, using Claude, which Anthropic makes. Anthropic also makes Claude Code, so weigh our links to it with that in mind. The facts come from Stack Overflow, Veracode, GitGuardian, GitHub, Anthropic and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Your company's security rules win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-developers/tests/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
