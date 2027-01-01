# Check a calculation

**Lesson page:** [automationsquad.ai/learn/ai-for-engineers/check-a-calculation/](https://automationsquad.ai/learn/ai-for-engineers/check-a-calculation/)  
**Course:** [AI for engineers](../README.md), lesson 3

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to use AI as the picky reviewer, and a calculator for the math.

**Have ready:** a calculation you've done, with nothing controlled in it.

## You do the math. It asks the annoying questions.

AI is a weak calculator and a decent nag. Did you check the cold case? Is that diameter or radius? Where did 1.5 come from? Let it ask. For the numbers, use a real tool, such as the tolerance stack here.

## Steps

1. **Try the tolerance stack.** It's [on this page](https://automationsquad.ai/learn/ai-for-engineers/check-a-calculation/#tool). Worst case and RSS, side by side.
2. **Send your method to AI with the request below.** General version. No real part.
3. **Answer each question in writing.** "Doesn't apply because..." is a fine answer.
4. **Check the result a second way.** By hand, by test, or by another engineer.

## Prompt: Review my calculation

It asks. It doesn't redo the math.

```text
Act as a careful checking engineer. Review my calculation. Don't redo it, and don't give me a new answer.

What it's for: [general]
Method and steps, with units: [paste]
Assumptions: [list]
Acceptance: [criterion and where it comes from]

Ask me, worst first:
- Units, signs, radius or diameter, gauge or absolute
- Which assumption, if wrong, changes the answer most?
- Load cases, temperatures or tolerances I didn't mention
- Any factor with no source next to it
- Places where I'm outside the range the method was made for
- One quick check I could do on paper

Quote the line for each point. If something can't be judged from what I gave you, say so.
```

## How to tell it worked

- You changed or defended at least one assumption.
- Every factor has a source.
- A second method lands close to the first.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. We used the diameter as the radius on purpose. It put that first.

```text
1. Radius or diameter
"Solid round bar, 20 mm. I = pi r^4 / 4 with r = 20 mm"
Is 20 mm the measured diameter or the radius? Did you carry the same reading into c in step 4?

2. The assumption that matters most
"weld at the wall is full strength"
What shows that it is?

3. No source
"under 165 MPa, from memory"
Which steel grade and which standard? Where does the 1.5 come from?

4. Not mentioned: the shelf's own weight, knocks, off-center loads, rust.

Quick check on paper: draw the circle. Mark the diameter, the radius and the outer edge. Compare them with steps 3 and 4.

Status: HOLD. It gave no new stress number, as we asked.
```

## If you get stuck

It praises your work? Say: "This part failed in service. Which line would you look at first?"

## More, when you need it

### Worst case or RSS?

Worst case adds every tolerance as if all parts hit their limit together. Nothing gets missed, and it costs more. RSS assumes the parts vary on their own around the middle value, which gives a smaller number. If one bad assembly could hurt someone, or your process runs off center, don't lean on RSS alone.

### Can AI write my spreadsheet or script?

Yes, and that's safer than asking it for the answer. Run it on a case you know, then on one with a silly input. The [developer course](https://automationsquad.ai/learn/ai-for-developers/tests/) shows how to test it.

## Sources

- ASCE: check AI output in proportion to the risk (PDF): https://www.asce.org/-/media/asce-images-and-files/initiatives/documents/asce-ai-race.pdf

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the NSPE, ASCE and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not engineering. Your code, your standards, your client's contract and your licensing board win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the NSPE, ASCE and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI, not engineering. Your code, your standards, your client's contract and your licensing board win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-engineers/check-a-calculation/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
