# How much water and energy AI uses

**Lesson page:** [automationsquad.ai/learn/ai-basics/water-and-energy/](https://automationsquad.ai/learn/ai-basics/water-and-energy/)  
**Course:** [AI basics](../README.md), lesson 11

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to explain what one AI question uses, with numbers you can trace, and what those numbers leave out.

**Have ready:** nothing. It's a short read.

## Per question: drops, not bottles

OpenAI says a typical ChatGPT question in July 2026 used 0.002 milliliters of water at the data center. Making its electricity used about 0.91 more, for data centers in the US. That's about a fifth of a teaspoon. Big jobs use far more, and nobody outside the company has checked the figures.

| One question | Typical | Average |
| --- | --- | --- |
| Electricity | 0.33 watt-hours, like 15 seconds of TV | 2.9 watt-hours, like 2 minutes of TV |
| Water at the data center | 0.002 mL | 0.97 mL |
| Water to make the electricity, US | 0.91 mL | 11 mL |
| Carbon, US | 0.15 g | 1.5 g |

## Steps

1. **Ask which number it is.** "Typical" is the middle question. "Average" is pulled up by a small number of huge jobs. Here the average uses about nine times the electricity.
2. **Ask what's counted.** Water at the building, or water at the power plant too? The second is much bigger.
3. **Look at the year.** A well-known estimate of a bottle for each short email is from 2024. Newer systems use less for the same work.
4. **Ask who measured it.** The figures here come from OpenAI and Google. They know the most, and they have a reason to look good.
5. **Look past one question.** A drop times billions is a lot in one town. Total use and the hottest days matter more to a local water supply.

## Prompt: Check a claim about AI and water

Paste any headline or post.

```text
Here is a claim: [paste it]
Search the web and open the original source.
Tell me:
1. Who measured it, and when
2. Whether it covers one question, one company or the whole industry
3. Whether it counts water at the power plant, and training
4. Whether anyone independent has checked it
Link every number to its source. If you can't find the source, say so.
```

## How to tell it worked

- You can say "typical" or "average" and mean it.
- The number has a year and a source.
- You know what it leaves out.

A real run by Claude on December 30, 2026, in Gemini. This is our summary. Some of its links went to weaker websites and not the original, so open them before you repeat a number.

```text
The claim: every ChatGPT question uses a whole bottle of water.

Its verdict: false.
- Where it comes from: a 2023 paper by Li, Yang, Islam and Ren. It said about half a liter for 10 to 50 answers from GPT-3, not for one.
- Newer numbers: OpenAI's report of December 9, 2026, on its July traffic.
- What's counted: water at the power plant, yes. Training, no.
- Checked by an outsider: no, not OpenAI's figures.

It also admitted: "I could not directly open/fetch the full PDF text of the arXiv or OpenAI PDFs".
```

## If you get stuck

Two sources disagree by a thousand times? Check the units first, then whether one counts power plants.

## More, when you need it

### How much water does ChatGPT use in a year, for one person?

Our sum, from OpenAI's numbers: 20 questions a day is 7,300 a year. The low column takes every question as typical, the high one as average. An average American uses about 310 liters of water at home in a single day.

| A year of 20 questions a day | All typical | All average |
| --- | --- | --- |
| Water at the data center | About 15 mL, a tablespoon | About 7 liters |
| Water to make the electricity | About 6.6 liters | About 80 liters |
| Electricity | About 2.4 kWh | About 21 kWh |

### What do OpenAI's numbers leave out?

- Training the models. OpenAI puts one recent model at about 2.43 watt-hours a question so far, on top
- Business traffic through its API
- Building the data centers and making the chips
- What any one data center does to the town around it

### How much does Gemini use?

In August 2025 Google said a typical text prompt used 0.24 watt-hours and 0.26 mL of water, about five drops. It didn't count training, pictures or video. Google and OpenAI measured different things in different years, so don't use these to pick a winner.

### Is ChatGPT bad for the environment?

One question is tiny next to a shower or a drive. The industry as a whole isn't tiny. One study put US data centers at 17 billion gallons of water used directly in 2023, up from 5.6 billion in 2014, for all their work and not only AI. Shaolei Ren, who studies this at UC Riverside, says the public information is "so limited".

### Where does the water go?

Data centers get hot, and many cool themselves by evaporating water. Power plants use water as well. Dry cooling can cut the water, but it can take more electricity.

### Can I use less?

- Ask one clear question instead of five vague ones. [How to write it](https://automationsquad.ai/learn/ai-basics/better-prompts/)
- Use the quick model for simple things
- Save long research, pictures and video for when you need them

## Sources

- OpenAI: How much water and electricity does AI use? December 9, 2026: https://openai.com/index/how-much-water-and-electricity-does-ai-use/
- ABC News: what the OpenAI study counts, December 11, 2026: https://6abc.com/story/how-energy-water-does-chatgpt-answer-use-openai-says-depends-heavily-request/20146369/
- Google: Measuring the environmental impact of AI: https://blog.google/outreach-initiatives/sustainability/google-ai-energy-efficiency/
- The New Stack: Google's figures and what they leave out: https://thenewstack.io/google-says-the-median-gemini-prompt-uses-5-drops-of-water/
- CalMatters: experts on AI and water, September 2026: https://calmatters.org/environment/2026/09/sam-altman-almonds-chatgpt-water/
- OfficeChai: older estimates compared: https://officechai.com/ai/chatgpt-water-use/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-basics/water-and-energy/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
