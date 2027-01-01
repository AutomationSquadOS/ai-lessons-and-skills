# When students use AI

**Lesson page:** [automationsquad.ai/learn/ai-for-teachers/students-and-ai/](https://automationsquad.ai/learn/ai-for-teachers/students-and-ai/)  
**Course:** [AI for teachers](../README.md), lesson 7

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to set a clear rule for each assignment and handle a suspicion fairly.

**Have ready:** your school's academic honesty policy.

## Don't let a detector decide

Stanford researchers ran seven AI detectors on essays by people writing in a second language. On average they flagged 61% of those human essays as AI. The same tools were near perfect on essays by US eighth graders.

Detectors have changed since that study. The lesson holds: a score isn't proof, and it can be wrong most often about the same students.

| Say it on the assignment | What it means |
| --- | --- |
| No AI | Your thinking only, start to finish |
| AI to get ready | Ideas and questions are fine. The writing is yours |
| AI with a note | Use it, then say where and what you changed |

## Steps

1. **Label each assignment.** One of the three lines above, printed at the top.
2. **Say why.** "I need to see how you build a paragraph" lands better than "because it's cheating".
3. **Collect the thinking.** Ask for notes, a draft or a two-minute chat. It helps honest students show their work.
4. **Suspicious? Talk first.** Ask the student to walk you through one paragraph. Start curious.
5. **Follow the school's process.** Bring the drafts and the conversation. A detector score alone isn't enough.

## Prompt: Test your own assignment

See what a student would get back before you hand it out.

```text
Here is an assignment I give in [grade and subject].

1. Do it the way a rushed student might ask you to. Keep it to one paragraph.
2. Tell me which parts you could do easily, and which parts need something only the student has: class discussion, a local place, their own data or a draft.
3. Suggest three changes that make the student's own thinking show. Keep the grading time about the same.
4. Write one sentence for the top of the page that says what AI use is allowed. My choice is: [no AI / AI to get ready / AI with a note].

Assignment:
[paste it]
```

## How to tell it worked

- Every assignment says what's allowed.
- Students can show how they got there.
- No one is accused because of a score.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened. The assignment was a one-paragraph opinion on social media, ninth grade. It also wrote the rushed student's paragraph.

```text
What AI can do easily: all of it. "Nothing in the current assignment requires knowledge that only the student has."

Three changes
1. Connect one reason to something discussed in class.
2. Add one specific observation from the student's school, community or daily life.
3. Explain which of the two reasons is more convincing, and why.

For the top of the page
You may use AI to help brainstorm, draft, or revise your paragraph, but you must include a brief note explaining how you used it and what thinking you contributed yourself.
```

## If you get stuck

Rule keeps getting argued? Ask the class to sort ten examples into "fine", "say so" and "not okay", then write the rule from that.

## More, when you need it

### Teach the class to doubt it

You run it on the screen. Students don't need accounts.

```text
Write a short paragraph on [topic we just studied] for [grade].
Include exactly three factual mistakes that a student who paid attention could catch.
Do not mark them. After the paragraph, leave a clear gap, then list the mistakes with corrections for the teacher only.
```

### What do I say to a student I suspect?

Try this order. It works whether or not they used it.

- "Tell me how you wrote this."
- "Which part was hardest?"
- "What does this sentence mean, in your words?"
- "Is there anything you'd like me to know?"

### Can our school get Google Search without the AI answers?

Soon. Google agreed to this on December 16, 2026, in a $1 billion settlement with the US Federal Trade Commission. K-12 schools will be able to choose a Search with no AI Overviews and no AI Mode. Parents get the same choice for a child's Google account.

It's due "in the coming months", with no exact date. Ask whoever runs your school's Google accounts to watch for the setting. Until then, students can choose the **Web** filter after a search.

### What did the detector study look at?

It used essays from the TOEFL, an English test. At least one of the seven detectors flagged 97% of them. The researchers point out that these tools tend to flag simpler wording, which is how many people write in a new language.

## Sources

- Stanford HAI: AI detectors biased against non-native English writers: https://hai.stanford.edu/news/ai-detectors-biased-against-non-native-english-writers
- OPB: schools can opt out of AI in Google Search, December 16, 2026: https://www.opb.org/article/2026/12/16/google-says-it-will-let-schools-using-its-search-tool-opt-out-of-ai-following-a-dollar1b-settlement/
- WJLA: Google settles with the FTC: https://wjla.com/news/nation-world/google-settles-with-ftc-for-1b-allows-parents-schools-opt-out-of-ai-mode-for-children-gemini-chatbot-coppa-rrt
- Google: AI Overviews in Search: https://support.google.com/websearch/answer/14901683

This course was written with AI help, using Claude, which Anthropic makes. The facts come from official pages, named surveys and the makers' help pages, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Your district's policy and your own judgment come first.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from official pages, named surveys and the makers' help pages, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Your district's policy and your own judgment come first. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-teachers/students-and-ai/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
