# Read and draft contract clauses

**Lesson page:** [automationsquad.ai/learn/ai-for-lawyers/contracts/](https://automationsquad.ai/learn/ai-for-lawyers/contracts/)  
**Course:** [AI for lawyers](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to get a clause in plain English, see what's missing and draft a cleaner version.

**Have ready:** a public contract or a blank form. Your firm's approved tool is the place for a live deal.

## Give it your checklist, not "review this"

"Review this contract" gets you a tour. A list of your own positions gets you something useful: where the draft matches, where it doesn't, and where it says nothing.

## Steps

1. **Write down your positions.** Five to ten lines. "Cap on damages: fees paid in the last 12 months."
2. **Send the request below.** It has to quote the draft for every point.
3. **Check each quote.** Search for the exact words in the document. No match means it made it up.
4. **Read the definitions yourself.** Trouble hides there, and in the exhibits. AI often reads clauses one at a time.
5. **Make the call.** Whether a risk is worth taking depends on the client, and it doesn't know the client.

## Prompt: Compare a contract with your checklist

Practice on a public contract. Many companies file theirs with the SEC.

```text
Compare this [type of contract] with my checklist. I act for the [buyer / seller / tenant / other].

Checklist:
[your position on each point, one per line]

Make a table: checklist point, what the contract says (exact quote and section number), match / differs / silent, and why it matters in one line.

Rules:
- Quote word for word. If there's no text on a point, write "Silent".
- Say when a defined term changes the meaning.
- After the table, list anything unusual that isn't on my checklist.
- Do not tell me whether to sign.

Contract:
[paste or attach it]
```

## How to tell it worked

- Every quote is in the document.
- "Silent" shows up where the contract says nothing.
- You read the definitions yourself.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. The lease clauses were invented for practice, and we checked the quotes against them.

```text
Rent up no more than 3% a year: DIFFERS
3.2: "Base Rent increases by five percent (5%) on each anniversary."

Landlord repairs roof and heating: DIFFERS
6.1: "Landlord shall maintain the roof and Building Systems."
1.1 changes the meaning. "Building Systems" leaves out "any unit that serves only the Premises."

Tenant can end early after year 3: SILENT

Not on your checklist:
15.3: "Landlord may relocate Tenant to comparable space on thirty (30) days' notice at Tenant's expense."
```

## If you get stuck

It skims a long contract? Send one article at a time and ask for the table each time.

## More, when you need it

### Put a clause in plain English

Good for a first read, and for explaining it to a client later.

```text
Rewrite this clause in plain English a business owner would understand.
Then tell me:
1. Who has to do what, and by when
2. What happens if they don't
3. Any word that could be read two ways
4. What the plain version leaves out

Do not say whether it's fair or enforceable.

Clause:
[paste it, with party names replaced by Buyer and Seller]
```

### Draft three versions of a clause

Ask for the trade-off with each one. Then fix the wording to fit your document's definitions.

```text
Draft three versions of a [type of clause] for a [type of contract] under [state] law.
A: favors my side. B: middle ground. C: the least I could accept.
Use short sentences and no "heretofore" or "witnesseth".
Under each, say in one line what I give up.
List every defined term I'd need to add.
Flag anything that may not be enforceable in [state], so I can research it. Do not cite authority.
```

### Compare two drafts

Use your word processor's compare tool for this. It catches every changed character. AI can miss one. Once you have the changes, ask it what they mean.

## Sources

- SEC EDGAR full-text search: public contracts to practice on: https://www.sec.gov/edgar/search/
- The Bar Examiner: ABA Formal Opinion 512 explained: https://thebarexaminer.ncbex.org/article/fall-2024/generative-artificial-intelligence-tools/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the ABA opinion, court coverage, university research and named law firms, listed at the end of each lesson. The prompts and examples are ours, and the clauses are made up. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and your state's rules come first.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the ABA opinion, court coverage, university research and named law firms, listed at the end of each lesson. The prompts and examples are ours, and the clauses are made up. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and your state's rules come first. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-lawyers/contracts/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
