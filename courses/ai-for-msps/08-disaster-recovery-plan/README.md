# A disaster recovery plan you've tried

**Lesson page:** [automationsquad.ai/learn/ai-for-msps/disaster-recovery-plan/](https://automationsquad.ai/learn/ai-for-msps/disaster-recovery-plan/)  
**Course:** [AI for MSPs and IT support](../README.md), lesson 8

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to know what comes back first, how long it takes, and what an hour costs.

**Have ready:** a list of what the office can't work without.

## A backup you've never restored is a hope

Two questions decide everything. How long can you be down? And how much work can you do twice? Tech people call them RTO and RPO. Ask the owner, not the IT person. The answer is different for the phones than for last year's photos.

| What | Can be down (RTO) | Can lose (RPO) |
| --- | --- | --- |
| Phones | 1 hour | Nothing to lose |
| Booking system | 4 hours | 15 minutes of work |
| Email | 8 hours | 1 hour |
| Shared files | 1 day | 1 day |
| Old photos | 2 weeks | 1 month |

## Steps

1. **Ask the owner the two questions.** For five things. The table is an example.
2. **Put a price on an hour.** The calculator is [on this page](https://automationsquad.ai/learn/ai-for-msps/disaster-recovery-plan/#tool).
3. **Fill in the [recovery plan](https://automationsquad.ai/learn-files/ai-for-msps/disaster-recovery-plan.md).** In the order things have to come back.
4. **Send the request below.** It looks for what you forgot.
5. **Restore one thing this week.** Time it. Write it in the [restore log](https://automationsquad.ai/learn-files/ai-for-msps/restore-log.csv).

## Prompt: What did my recovery plan forget?

No machine names, addresses or passwords. Say "booking system".

```text
Poke holes in my disaster recovery plan. Be picky.

Business: [type], [number] people, [number] places
What has to come back, in order, with how long we can be down and how much we can lose:
[paste the table]
Backups: [what, how often, where, who can reach them]
Last restore we really did: [what, when, how long it took]

Ask me about each of these, one at a time, and wait:
1. What does each thing need before it can start? Internet, sign-in, a license, another system. Is my order still right?
2. If the office burned down tonight, where would we sit, and on what computers?
3. Who has the passwords to the backups, and what if that person is the one missing?
4. Could somebody who broke into our network delete the backups too?
5. Does my last real restore time fit what I promised?

Then list the holes, worst first. For each: the cheapest thing that would close it. Mark anything you assumed. Don't name products, and don't tell me the plan is good.
```

## How to tell it worked

- You restored something, and wrote down how long it took.
- One copy can't be reached from the office network.
- Two people can do it, not one.

An example written by Automation Squad, not a real result:

```text
WORST FIRST
1. You promised 4 hours for the booking system. Your last restore took 9. Fix: try a smaller one this week, and see what's slow.
2. The backup password is in the password manager, which is on the server. Fix: a sealed envelope, two places.
3. Sign-in comes back after email in your list. Email needs it. Swap them.

I ASSUMED
That your internet provider works. Does your second place use the same one?
```

## If you get stuck

No time for a plan? Restore one file today. You'll learn more from that than from ten pages.

## More, when you need it

### What's the 3-2-1 rule?

Three copies of what matters, on two kinds of storage, with one somewhere else. CISA adds: keep a copy that's offline, and test that you can bring it back, all of it and just a part.

### Disaster plan or incident plan?

The [incident plan](https://automationsquad.ai/learn/ai-for-msps/incident-response-plan/) is about the attack: who leads, who to call. This one is about getting back to work, after an attack, a flood or a dead disk. You need both, and they should name the same people.

### It's all in the cloud. Do we need backups?

Usually, yes. The cloud company keeps its service running. If somebody deletes your folder, that may be your problem. Read what your plan covers, and try to bring back a deleted file.

## Sources

- CISA: back up business data: https://www.cisa.gov/back-business-data
- NIST: how MSPs should handle backups (PDF): https://www.nccoe.nist.gov/sites/default/files/library/supplemental-files/msp-protecting-data-extended.pdf

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CISA, NIST, Microsoft, Google, Nerdio, Kaseya and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Fernhill IT is invented, and the prompts have not been run. It isn't legal or insurance advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CISA, NIST, Microsoft, Google, Nerdio, Kaseya and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Fernhill IT is invented, and the prompts have not been run. It isn't legal or insurance advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-msps/disaster-recovery-plan/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
