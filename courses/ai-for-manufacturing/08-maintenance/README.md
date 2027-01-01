# Fix it before it stops

**Lesson page:** [automationsquad.ai/learn/ai-for-manufacturing/maintenance/](https://automationsquad.ai/learn/ai-for-manufacturing/maintenance/)  
**Course:** [AI for manufacturing](../README.md), lesson 8

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to turn a 300-page manual into a maintenance checklist somebody will do.

**Have ready:** the manual for one machine, as a PDF.

## The schedule is on page 212

Every machine comes with a maintenance plan, and nobody has read it since the truck left. AI can pull it out in a few minutes. Make it give you the page for every line, and check them, because a made-up grease interval looks just like a real one.

## Steps

1. **Get the right manual.** Exact model and year, from the maker's site.
2. **Attach it and send the request below.** A public manual is fine to upload.
3. **Open every page it names.** Cross out any line you can't find.
4. **Fill in the [checklist](https://automationsquad.ai/learn-files/ai-for-manufacturing/maintenance-checklist.md).** Hang it on the machine with a pen on a string.
5. **Put a name on each line.** "Everyone" means nobody.

## Prompt: Pull the maintenance plan out of this manual

Attach the manual first.

```text
I've attached the manual for our machine: [make, model, year]. It runs about [hours] a week, in a shop that is [dusty, humid, clean].

Pull out the maker's own maintenance plan. Use only this manual.

1. Make a table: task, how often, what it needs, the page number, and a short quote from that page
2. Group it: every shift, every week, every month, every year
3. Mark each task OPERATOR or TECHNICIAN only if the manual says so. Otherwise write ASK
4. Mark any task where the machine must be off with [OUR LOCKOUT PROCEDURE]. Don't write the lockout steps
5. List the spare parts the manual says to keep on the shelf
6. List what you looked for and couldn't find

Never fill a gap from another machine or from general knowledge. If a page can't be read, tell me which one.
```

## How to tell it worked

- Each line has a page number, and you opened it.
- The daily list takes five minutes.
- It's signed, and last week's is signed too.

An example written by Automation Squad, not a real result:

```text
Every shift
| Check way oil level | operator | p. 212 | "Fill to upper line" |
| Clear chips from the door track | ASK | p. 214 |

Every month
| Clean the cabinet filter | [OUR LOCKOUT PROCEDURE] | p. 219 |

Couldn't find: how often to change the coolant. The manual sends you to the coolant maker.

Couldn't read: page 221. The scan is too dark.
```

## If you get stuck

Manual too big to upload? Find the maintenance chapter in the table of contents and upload only that.

## More, when you need it

### Why won't you let AI write lockout steps?

Because someone's hand is in there. OSHA wants written steps for shutting down, isolating and testing that equipment, with few exceptions, and an inspection of each procedure at least once a year. Those come from a person who has stood at the machine and found every source of power, air and stored energy.

### Can it help when the machine is down?

A little. Give it the exact alarm number and the manual, and ask what the manual says it means and what to check first. Don't ask it how to get around a guard or a door switch. If it suggests that, close it and call the maker.

### Can AI tell us when a part will fail?

That's called predictive maintenance. It needs sensors and a history of failures, and most small shops have neither yet. A signed checklist gets you the history.

### How do I remind people?

Not with AI. A repeating calendar event or a simple [notification](https://automationsquad.ai/tasks/notifications/) does it better, because it's the same rule every time.

## Sources

- OSHA: control of hazardous energy, 1910.147: https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147
- 29 CFR 1910.147, full text: https://www.law.cornell.edu/cfr/text/29/1910.147

This course was written with AI help, using Claude, which Anthropic makes. The facts come from OSHA, the Bureau of Labor Statistics, ASQ, NIST, the federal rules and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and parts in them are invented, and the prompts have not been run. It isn't legal, export or safety advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from OSHA, the Bureau of Labor Statistics, ASQ, NIST, the federal rules and the other sources listed at the end of each lesson. The prompts and examples are ours, the shops and parts in them are invented, and the prompts have not been run. It isn't legal, export or safety advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-manufacturing/maintenance/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
