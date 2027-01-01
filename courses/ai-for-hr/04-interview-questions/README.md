# Interview questions and a scoring guide

**Lesson page:** [automationsquad.ai/learn/ai-for-hr/interview-questions/](https://automationsquad.ai/learn/ai-for-hr/interview-questions/)  
**Course:** [AI for HR and recruiting](../README.md), lesson 4

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to ask everyone the same good questions and score the answers the same way.

**Have ready:** the skills list from lesson 1.

## Same questions, same order, same scale

That's called a structured interview. The federal government's HR office describes it the same way: one set of questions, one order, one rating scale. AI is handy for the slow part: writing what a weak, solid and strong answer sounds like before you meet anyone.

## Steps

1. **Pick four to six skills.** One question each. That fills 45 minutes.
2. **Send the request below.** It writes the questions and the guide together.
3. **Answer them yourself.** If you can't get a 5, the guide is off.
4. **Copy it to the scorecard.** Use the [blank scorecard](https://automationsquad.ai/learn-files/ai-for-hr/interview-scorecard.csv). Print one for each interviewer.
5. **Score before you talk.** Each interviewer writes a score alone. Then compare notes.

## Prompt: Questions with a scoring guide

It's about the job. No candidate details.

```text
Write a structured interview for a [job title].
Skills to check: [four to six]
Time: [45] minutes

For each skill:
1. One main question, about something they did or how they'd handle a real situation in this job
2. One follow-up to use if the answer is vague
3. What a 1, a 3 and a 5 sound like, as things I could hear

Rules:
- No trick questions or brain teasers
- Don't reward confidence, polish or big company names
- Nothing that touches age, family, health, religion, citizenship or arrests
- Allow examples from school, volunteer work or home

End with two minutes on what to tell the candidate about next steps.
```

## How to tell it worked

- Two interviewers land within a point of each other.
- Every question ties to a skill in the ad.
- You could show the notes to a candidate without wincing.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened to one of the four skills.

```text
Skill 1: Staying calm with upset visitors

Main question: A visitor arrives at the front desk upset because they have been waiting and believe their appointment has been overlooked. How would you handle the situation?

If the answer is vague: What specifically would you say to the visitor, and what would you do next?

What you might hear:
- 1: "I'd tell them they'll have to wait. There's nothing I can do about it."
- 3: "I'd listen, acknowledge their frustration, check their appointment and explain what I can do to help."
- 5: "I'd acknowledge their frustration, verify their appointment, contact the appropriate staff member and give them a realistic update. I'd keep them informed and seek assistance if the situation escalated."
```

## If you get stuck

Everyone scores a 4? Your 5 is too easy or your 3 is too vague. Rewrite those two lines.

## More, when you need it

### Practice before the real thing

Useful for managers who rarely interview.

```text
Play a candidate for a [job title]. Invent the person. Label it PRACTICE.
Give decent but vague answers, so I have to use follow-up questions.
I'll ask [three] questions, one at a time.
Then step out and tell me: where I led you, where I should have dug deeper, and any question I shouldn't ask in a real interview.
```

### What if a candidate uses AI?

Decide your rule and print it in the invitation. In Gartner's 2025 research, 39% of candidates said they had used AI in applications, and 6% admitted to interview fraud. A follow-up such as "walk me through that step" does more than any detector.

### Can AI score the answers?

Leave it out. That's the kind of use the state and city laws in [lesson 2](https://automationsquad.ai/learn/ai-for-hr/hiring-rules/) are about. Write the score by hand, with one line that says why.

## Sources

- US Office of Personnel Management: structured interviews: https://www.opm.gov/policy-data-oversight/assessment-and-selection/structured-interviews/
- EEOC: what shouldn't I ask when hiring?: https://www.eeoc.gov/employers/small-business/what-shouldnt-i-ask-when-hiring
- Gartner, July 2025: candidates, AI and fraud: https://www.gartner.com/en/newsroom/press-releases/2025-07-31-gartner-survey-shows-just-26-percent-of-job-applicants-trust-ai-will-fairly-evaluate-them

This course was written with AI help, using Claude, which Anthropic makes. The facts come from federal and city agencies, law firms and named surveys, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and hiring rules differ by state and city.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from federal and city agencies, law firms and named surveys, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't legal advice, and hiring rules differ by state and city. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-hr/interview-questions/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
