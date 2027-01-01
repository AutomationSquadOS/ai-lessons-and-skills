# Review AI code before you merge

**Lesson page:** [automationsquad.ai/learn/ai-for-developers/review-ai-code/](https://automationsquad.ai/learn/ai-for-developers/review-ai-code/)  
**Course:** [AI for software developers](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to read a diff for the mistakes AI makes most.

**Have ready:** a diff that AI wrote.

## It looks tidy. That's the trap.

Bad human code looks bad. Bad AI code has nice names and comments. In Veracode's 2026 tests, about 44% of AI coding tasks brought in a risky security hole. So read it as if a stranger sent it.

| Look for | Ask |
| --- | --- |
| A new package | Does it exist, who runs it, do we need it? |
| User input | Where does it go? A query, a page, a file path? |
| Permissions | What stops me from opening someone else's record? |
| Swallowed errors | Who'd find out if this failed? |
| Files you didn't expect | Why did it touch this? |

## Steps

1. **Read the file list first.** Anything that wasn't in the plan goes back.
2. **Look up every new package.** In a 2026 study, 3.6% to 5% of the package names AI wrote didn't exist. Thieves register names like those.
3. **Send the request below in a new chat.** The one that wrote it is a soft judge.
4. **Run your scanners and tests.** Then a person says yes. That person can explain the change.

## Prompt: Review this like you'll be on call

New chat, only the diff and the goal.

```text
Review this diff. You didn't write it, and you'll be on call for it tonight.

Goal: [one line]
Diff: [paste, no secrets]

Only report problems you can point to. For each: the line, what input or timing breaks it, what the user would see, and how sure you are.

Check in this order:
1. Can someone see or change data that isn't theirs?
2. Does outside input reach a query, a command, a page or a file path?
3. New packages: name each one so I can look it up
4. Errors that vanish, retries with no limit, work that could run twice
5. Anything changed that the goal didn't ask for
6. Tests that would still pass if the feature were broken

Skip style. If you find nothing, say what you couldn't check.
```

## How to tell it worked

- You sent something back.
- Every new package has a real home page and real users.
- You could defend each line in review.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We planted the bugs in a small invented change. It read the code but didn't run it.

```text
Verdict: REQUEST CHANGES. Do not deploy tonight.

- Line 3: no ownership check. A logged-in customer can request another customer's invoice.
- Lines 3 and 4: SQL injection. An invoice ID can contain SQL.
- Line 5: unvalidated file path. A stored file name could point outside the invoice folder.
- Line 6: empty catch block. The request hangs and no error is logged.
- Line 4: a download counter nobody asked for.
- Lines 8 to 11: the test only checks that a response exists, so a 403 or a wrong file still passes.

Limits: I cannot verify requireLogin or database permissions from this diff. I have not executed the code.
```

## If you get stuck

Diff too big to read? Then it's too big to merge. Ask for it in three parts.

## More, when you need it

### Write a pull request people will read

Reviewers need the why. The diff has the what.

```text
Write a pull request description. Goal: [one line]. What I did: [notes]. How I tested it: [what I really ran]
Why first, then what changed in three bullets, how to try it, what could go wrong, and how to undo it.
Say where you'd like extra eyes. Don't claim a test I didn't list. Under 200 words.
```

### Should I say AI wrote it?

Follow your team's rule. Some open source projects want it stated, and some don't take it at all. Either way, you answer for it, so don't open a pull request that you can't explain.

## Sources

- Veracode: AI code security report, July 2026: https://www.veracode.com/blog/2026-genai-code-security-report-ai-risk
- arXiv, November 2026 version: made-up package names: https://arxiv.org/abs/2605.17062

This course was written with AI help, using Claude, which Anthropic makes. Anthropic also makes Claude Code, so weigh our links to it with that in mind. The facts come from Stack Overflow, Veracode, GitGuardian, GitHub, Anthropic and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Your company's security rules win.

---

This course was written with AI help, using Claude, which Anthropic makes. Anthropic also makes Claude Code, so weigh our links to it with that in mind. The facts come from Stack Overflow, Veracode, GitGuardian, GitHub, Anthropic and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Your company's security rules win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-developers/review-ai-code/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
