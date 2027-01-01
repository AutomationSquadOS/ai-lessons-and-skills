# The report after an outage

**Lesson page:** [automationsquad.ai/learn/ai-for-msps/root-cause-analysis/](https://automationsquad.ai/learn/ai-for-msps/root-cause-analysis/)  
**Course:** [AI for MSPs and IT support](../README.md), lesson 5

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to write a root cause analysis the client reads to the end.

**Have ready:** the chat and the tickets from your last outage.

## "Somebody made a mistake" is where you start

Yes, a tech restarted the wrong server. Why could they? Both had nearly the same name, and nothing asked "are you sure?" That's the cause you can fix. Google's engineers write these reports without blame, and assume everybody meant well with what they knew. Otherwise people stop telling you what happened.

| Part | What goes in |
| --- | --- |
| In one line | What broke, for whom, how long |
| Timeline | Times from logs, not from memory |
| What it cost them | People stopped, hours, orders |
| The cause | With proof next to it |
| What helped it along | No alarm, old note, only one person knew |
| What we changed | One name and one date each |

## Steps

1. **Save the chat and the logs the same day.** They roll away.
2. **Write the times down first.** No reasons yet.
3. **Send the request below.** With names swapped for Tech A, SERVER-1.
4. **Prove the cause.** Can you make it happen again, somewhere safe?
5. **Fill in the [outage report](https://automationsquad.ai/learn-files/ai-for-msps/root-cause-analysis.md).** One page goes to the client. The rest stays with you.

## Prompt: Ask me why until we can fix it

No client names, no addresses. "Tech A" will do.

```text
Help me write a root cause analysis for an IT outage. You weren't there, so ask. Don't guess the cause.

What broke: [service], for [number] people, from [time] to [time]
Notes with times, names swapped:
[paste]

PART 1. Make a timeline from my notes. One line for each time. Mark gaps longer than 15 minutes with [WHAT HAPPENED HERE?]. Mark anything without a source as FROM MEMORY.

PART 2. Ask me "why" one question at a time, and wait. If I answer with a person ("he forgot", "human error"), ask what made that easy to do. Stop when we reach something we can change. Then ask: why didn't we notice sooner?

PART 3. Show the chain. Put PROVEN or GUESS on each line, and what would prove the guesses.

PART 4. Suggest up to four fixes. Each needs one owner and a date from me. Say which one would have stopped THIS outage, and which only makes it shorter.

PART 5. Write the client's page, under 200 words: what happened, what it did to them, why, what we changed. Say sorry once. No blame, no "unprecedented", nothing marked GUESS.
```

## How to tell it worked

- The cause is a thing, not a person.
- Each fix has one name and one date.
- You'd be fine if the client read all of it.

An example written by Automation Squad, not a real result:

```text
WHY
1. Why did the phones stop? SERVER-1 restarted. PROVEN, log 10:42.
2. Why? Tech A meant to restart SERVER-7. PROVEN.
3. Why was that easy to mix up? Same name, one digit. PROVEN.
4. Why did nothing stop it? No question before a restart. PROVEN.

WHY NOT SOONER?
The alarm goes to a mailbox. GUESS. Check who reads it.

FIX
Stops it: ask for the server's name before a restart. Owner: [ ] Date: [ ]
Shorter: send the alarm to the on-call phone.
```

## If you get stuck

Never found the cause? Say so. "We don't know yet. Here's what we're watching, and until when." Clients forgive that. They don't forgive a made-up one.

## More, when you need it

### Root cause analysis or postmortem?

Nearly the same page. Google calls a postmortem a written record of what happened, what it did, what you did, the causes, and what you'll do so it doesn't come back.

### Does every outage need one?

No. Pick a line and keep to it: more than 30 minutes, lost data, or the same thing twice.

### It was a break-in, not a failure

Stop. Call the lawyer and the insurer before you write anything a client will read. See the [incident plan](https://automationsquad.ai/learn/ai-for-msps/incident-response-plan/).

### It's about a bad part, not a server

Then use the one for factories: [find out why it was bad](https://automationsquad.ai/learn/ai-for-manufacturing/root-cause/).

## Sources

- Google: postmortems without blame: https://sre.google/sre-book/postmortem-culture/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CISA, NIST, Microsoft, Google, Nerdio, Kaseya and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Fernhill IT is invented, and the prompts have not been run. It isn't legal or insurance advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CISA, NIST, Microsoft, Google, Nerdio, Kaseya and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Fernhill IT is invented, and the prompts have not been run. It isn't legal or insurance advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-msps/root-cause-analysis/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
