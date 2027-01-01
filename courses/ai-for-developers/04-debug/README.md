# Debug with a second pair of eyes

**Lesson page:** [automationsquad.ai/learn/ai-for-developers/debug/](https://automationsquad.ai/learn/ai-for-developers/debug/)  
**Course:** [AI for software developers](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to get to the cause, not a patch that hides it.

**Have ready:** a bug you can make happen on purpose.

## Ask for suspects, not a fix

Paste an error and AI will hand you a fix. Often it's a check that hides the symptom. So hold the fix back. Ask what could cause this, and what quick test would rule each one out. You run the tests.

## Steps

1. **Make it fail on command.** The smallest input that breaks it.
2. **Collect three things.** The full error, what you expected, and what changed last.
3. **Send the request below.** Clean the log with the [secret checker](https://automationsquad.ai/learn/ai-for-developers/keep-secrets-out/) first.
4. **Write the failing test before the fix.** Then fix it, and watch the test turn green.

## Prompt: List the suspects

No fix allowed yet.

```text
Help me find the cause of a bug. Don't suggest a fix yet.

Expected: [what]
Happened: [what, with the full error]
How to make it happen: [steps]
What changed recently: [commit, version, config, data]
Already ruled out: [list]
Code: [paste the part, or name the files]

1. List up to five possible causes, most likely first. Point to the line or fact behind each one
2. For each, one quick test that would prove it wrong
3. Which single test should I run first, because it splits the list best?
4. What else would I need to show you?

I'll come back with results. If my story doesn't fit the error, say so.
```

## How to tell it worked

- You can say why it broke in one sentence.
- A test fails without the fix.
- The fix is smaller than you feared.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. The bug is one we made up, so nothing was fixed or confirmed.

```text
Most likely first:
1. The server's time zone changed to UTC. getDate() uses the server's local time, and the server just moved. In winter, 7 PM in New York is midnight UTC.
2. The day in the report request is worked out in UTC.
3. The time was saved wrong when the sale was made.
4. Something changes the rows before this code sees them.
5. The date text doesn't match: 2026-1-5 against 2026-01-05. This may be a separate bug.

Run this test first: log one 8 PM sale inside the live app. Show its saved time, the server's time zone, the day the code works out and the day the report asked for.

One useful prediction: if UTC is the cause, the cutoff should move to 8 PM in summer.
```

## If you get stuck

Three wrong fixes in a row? Undo them all, start a new chat, and share only facts you've checked.

## More, when you need it

### It only breaks in production

Don't give an agent production access to find out.

```text
This works on my machine and fails in production. Error: [cleaned]. Differences I know of: [versions, traffic, data size, settings, region]
List what usually differs between the two and could cause this error. For each, a check that only reads and changes nothing.
Then write one log line I could add that would tell the top two apart, with no personal data in it.
```

### Write up what happened

For the team, without blame.

```text
Turn these notes into a short incident write-up. [paste, no customer names]
What users saw, when it started and ended, the cause, how we found it, what we fixed, what we'll do next with an owner for each.
No blame, no names of people, no guesses. Mark gaps as [unknown]. One page.
```

## Sources

- Stack Overflow survey, October 2026: https://stackoverflow.co/company/press/archive/stack-overflow-annual-developer-survey-ai-trust-conditional/

This course was written with AI help, using Claude, which Anthropic makes. Anthropic also makes Claude Code, so weigh our links to it with that in mind. The facts come from Stack Overflow, Veracode, GitGuardian, GitHub, Anthropic and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Your company's security rules win.

---

This course was written with AI help, using Claude, which Anthropic makes. Anthropic also makes Claude Code, so weigh our links to it with that in mind. The facts come from Stack Overflow, Veracode, GitGuardian, GitHub, Anthropic and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Your company's security rules win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-developers/debug/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
