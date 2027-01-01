# An incident response plan for a small office

**Lesson page:** [automationsquad.ai/learn/ai-for-msps/incident-response-plan/](https://automationsquad.ai/learn/ai-for-msps/incident-response-plan/)  
**Course:** [AI for MSPs and IT support](../README.md), lesson 7

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to know who does what in the first hour of a break-in.

**Have ready:** the phone numbers of your insurer and a lawyer.

## Print it. Your email will be down

Most plans are 30 pages in a folder on the server that just got locked. You need two pages on paper: who leads, who to call, and what to do first. CISA, the US cyber agency, says the person who leads shouldn't touch a keyboard. They watch the clock and talk to people.

- **1. Find out which machines are hit, and cut them off.** Pull the cable, turn off the Wi-Fi.
- **2. Don't switch them off,** unless you can't cut them off any other way. You'd lose clues.
- **3. Talk by phone.** Somebody may be reading your email.
- **4. Call the insurer and the lawyer** before you clean anything up.
- **5. Then bring back what matters most.** From a backup you've checked.

## Steps

1. **Fill in the [incident plan](https://automationsquad.ai/learn-files/ai-for-msps/incident-response-plan.md).** Two pages for each client. Three names and their cell phones.
2. **Read the insurance papers.** Many say who to call first, and who you may hire.
3. **Ask a lawyer who has to be told, and how fast.** It depends on the state and on the data.
4. **Send the request below and play it.** An hour, with the real people. CISA calls it a tabletop exercise.
5. **Print it, and check it every three months.** Phone numbers go stale first.

## Prompt: Play our bad day

Use a made-up company name. Leave out your real weak spots.

```text
Run a practice for our incident plan. You're the one who tells the story. We're a [type of business] with [number] people. Don't teach attacks. This is about who decides what.

Our roles: [who leads, who does the tech work, who talks to people]
What we can't work without: [three things]
Backups: [how often, where, last time we restored one]

1. Start: it's [Friday, 4:40 PM]. Somebody reports something odd. Two sentences. Then ask: "What do you do, and who does it?"
2. Wait for our answer. Give the next bit of news based on it. Six rounds at most
3. Put in these surprises: the person who leads is on a plane, email is down, a client calls and asks, somebody wants to wipe the machine
4. Ask once: "Who's allowed to decide that?"
5. At the end: what we did well, where nobody knew, and the five lines to add to our plan

Don't tell us what the law says about notice. Write [ASK THE LAWYER]. Don't say we'd have been fine.
```

## How to tell it worked

- Three people have it on paper, at home too.
- Somebody other than the best tech leads.
- You found at least one thing nobody knew.

An example written by Automation Squad, not a real result:

```text
ROUND 2, 4:55 PM
The files on the shared drive have strange names now. A salesperson asks if she should restart.
What do you do, and who tells her?

AT THE END
Nobody knew: the insurer's night number. Who may pull the plug on the web shop.

ADD TO THE PLAN
1. Insurer: [number], policy no. on paper
2. "Don't restart. Pull the cable. Call Sam." On a sticker, on every desk.
```

## If you get stuck

It's happening right now? Close this page. Cut the machines off the network, pick up a phone, and call your insurer. US help: [CISA's ransomware page](https://www.cisa.gov/stopransomware/ive-been-hit-ransomware).

## More, when you need it

### How fast do we have to tell people?

In the US each state has its own rule. A 2026 survey by Privacy Rights Clearinghouse counts 20 with a number of days, and the shortest is 30. Health and finance have more rules, and your contracts may say less time. Ask a lawyer now, while it's quiet.

### What about the 72-hour rule?

A US rule is coming for companies in key fields like energy, health and finance: 72 hours to report a big attack, 24 after paying a ransom. It went to the White House for review in October 2026. Look up where it stands, and ask if your clients are covered.

### Should we pay?

That's for the owner, the lawyer, the insurer and the FBI. Not for IT, and not for a chatbot.

## Sources

- CISA: incident response plan basics (PDF): https://us-cert.gov/sites/default/files/publications/Incident-Response-Plan-Basics_508c.pdf
- CISA: I've been hit by ransomware: https://www.cisa.gov/stopransomware/ive-been-hit-ransomware
- Privacy Rights Clearinghouse: breach laws, 2026: https://privacyrights.org/resources-tools/reports/data-breach-notification-laws-50-state-survey-2026-edition
- HIPAA Journal: the 72-hour rule, October 2026: https://www.hipaajournal.com/cisa-circia-final-rule-white-house-review/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CISA, NIST, Microsoft, Google, Nerdio, Kaseya and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Fernhill IT is invented, and the prompts have not been run. It isn't legal or insurance advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from CISA, NIST, Microsoft, Google, Nerdio, Kaseya and the other sources listed at the end of each lesson. The prompts, examples and templates are ours, Fernhill IT is invented, and the prompts have not been run. It isn't legal or insurance advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-msps/incident-response-plan/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
