# Check every citation

**Lesson page:** [automationsquad.ai/learn/ai-for-lawyers/check-citations/](https://automationsquad.ai/learn/ai-for-lawyers/check-citations/)  
**Course:** [AI for lawyers](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to catch a fake or misused cite before a judge does.

**Have ready:** a draft with citations in it. Any draft, not just one AI touched.

## If you didn't open it, don't cite it

Fake cases look perfect. They have a reporter, a page and a plausible name. One researcher's database had 2,478 cases on December 28, 2026, and 1,646 were in the United States. Asking the AI "is this real?" doesn't count as a check.

- **Does it exist?** Look it up in a real database
- **Does it say that?** Read the page, not the headnote
- **Is the quote exact?** Compare word for word
- **Is it still good?** Run a citator

## Steps

1. **List every cite.** Use the request below, or do it by hand. Count them, so none slips by.
2. **Look each one up.** CourtListener's free [citation lookup](https://www.courtlistener.com/c/) finds many US cases. Westlaw, Lexis or a law library covers the rest.
3. **Read the part you rely on.** Find the page. A real case cited for something it doesn't say is still a problem.
4. **Run a citator.** CourtListener tells you a case exists. It doesn't replace KeyCite or Shepard's.
5. **Fill in the log.** Print the [citation log](https://automationsquad.ai/learn-files/ai-for-lawyers/citation-check-log.csv). One line for each cite, with initials.

## Prompt: Pull every cite into a list

For a public or filed document. Use your firm's approved tool for a draft from a live matter.

```text
List every citation in the document below. Do not check them, fix them or add any.

Make a table with these columns:
1. Number, in order of appearance
2. The cite exactly as written
3. Page where it appears
4. What the document says the source stands for, in one line
5. Any quoted words, exactly as written
6. Blank: "Opened by"
7. Blank: "Result"

Include statutes, rules, regulations, record cites and "id." cites.
At the end, give me the total count so I can compare it with my own.

Document:
[paste or attach it]
```

## How to tell it worked

- Your count matches the table.
- Every line has initials from someone who opened the source.
- No quote changed between the source and the draft.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened from a table. The page and its cites are invented. We counted eight too.

```text
1. Marlow v. Pinecrest Apts., 512 Ex. 3d 118, 121 (2014)
Stands for: a landlord who keeps a deposit without a list owes all of it.

2. Id. at 122
Quoted words: "good faith is no excuse."

3. Ex. Rev. Code § 41.207(b)
4. Tr. 34:5-12
5. Ex. C.
6. See Osei v. Lakeview Mgmt. Co., 530 Ex. 3d 77 (App. 2016)
7. but see Id. at 80 (limiting doubling to willful conduct)
8. Local Rule 7.2

Total: 8. "No citations were checked, corrected, or added."
```

## If you get stuck

Can't find a case anywhere? Assume it doesn't exist. Take it out, then recheck everything near it.

## More, when you need it

### Connect CourtListener to Claude

Free Law Project, the nonprofit behind CourtListener, offers a connector for Claude. You need a free CourtListener account. In Claude, open Customize, then Connectors, then Browse Connectors, and look for CourtListener. Free Law suggests asking it this:

```text
Verify every citation in this brief and flag anything that looks off.
```

### Who gets caught out by this?

Everyone. Of the 2,478 cases in Damien Charlotin's database, 1,396 involved people representing themselves and 997 involved lawyers. He is a researcher who collects published decisions, so the real number is probably higher.

### I already filed one. What now?

Tell your supervising lawyer or your ethics counsel right away. Your duty of candor to the court is likely in play, and quick correction matters. Don't ask a chatbot how to handle it.

## Sources

- Damien Charlotin: AI hallucination cases database: https://www.damiencharlotin.com/hallucinations/
- CourtListener: citation lookup: https://www.courtlistener.com/c/
- Free Law Project: CourtListener inside Claude: https://free.law/2026/05/12/courtlistener-is-now-available-inside-claude/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the ABA opinion, court coverage, university research and named law firms, listed at the end of each lesson. The prompts and examples are ours, and the clauses are made up. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and your state's rules come first.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the ABA opinion, court coverage, university research and named law firms, listed at the end of each lesson. The prompts and examples are ours, and the clauses are made up. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and your state's rules come first. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-lawyers/check-citations/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
