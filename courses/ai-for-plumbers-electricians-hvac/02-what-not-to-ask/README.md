# What never to ask a chatbot

**Lesson page:** [automationsquad.ai/learn/ai-for-plumbers-electricians-hvac/what-not-to-ask/](https://automationsquad.ai/learn/ai-for-plumbers-electricians-hvac/what-not-to-ask/)  
**Course:** [AI for plumbers, electricians and HVAC](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to tell the paperwork questions from the ones that can hurt someone.

**Have ready:** the last trade question you typed into your phone.

## If it can burn, flood or shock, ask a person

AI answers in the same calm voice when it's right and when it's wrong. It mixes up code years, states and units. Use it to find where to look, then read the page yourself.

| Ask AI | Ask the book, the maker or the inspector |
| --- | --- |
| "Which part of the code covers this?" | "What size wire do I need?" |
| "What questions should I ask tech support?" | "Can I vent it this way?" |
| "Explain this error code to a homeowner" | "Is it safe to leave on?" |

## Steps

1. **Try the picker.** It's [on this page](https://automationsquad.ai/learn/ai-for-plumbers-electricians-hvac/what-not-to-ask/#tool). Choose what you have and where it would go.
2. **Use the maker's manual.** Search the model number and open the PDF from the maker's own site.
3. **Take out what identifies a customer.** Name, address, alarm codes, when they're away.
4. **Tell your crew.** One line: AI for words, never for wires.

## Prompt: Help me ask tech support a better question

It writes the question. The maker answers it.

```text
I'm calling a manufacturer's tech support line. Help me get to the answer fast. Don't try to solve it.

Equipment: [type, brand, model]
What it's doing: [symptoms]
What I've measured: [readings with units]
What I've already tried: [list]

Give me:
1. A 20-second summary to say when they pick up
2. What they'll likely ask that I haven't checked yet
3. What to write down before I hang up, such as a case number or a bulletin number

Don't suggest a repair, a setting or a part.
```

## How to tell it worked

- The answer came from the maker, the code or the inspector.
- Your chats have no addresses in them.
- Everyone on the crew knows the rule.

A real run by Claude on December 30, 2026, in ChatGPT with made-up data. Shortened.

```text
Say this when they pick up
"I have a gas furnace, model [model number]. It starts, runs for approximately three minutes, shuts off, and tries again. I've measured a temperature rise of 72°F against a nameplate range of 35 to 65°F. The filter is new and all vents are open. What information do you need from me to narrow this down?"

They'll likely ask
- Model and serial number
- Fault code
- Where and when you measured the temperatures
- Whether the blower keeps running after shutdown
- Whether the thermostat is still calling for heat

Write down
- Case number
- Technician's name and callback number
- Bulletin number
- Whether it's safe to keep running
```

## If you get stuck

Tempted because it's 9 pm and nobody's answering? Make it safe, shut it off and come back tomorrow.

## More, when you need it

### A customer says ChatGPT told them it's something else

It'll happen more and more. Don't argue with the phone. Show them.

```text
Write what I can say to a customer who shows me an AI answer about their [problem]. I disagree with it.
30 seconds, friendly, no eye-rolling. Say what I found when I looked, offer to show them, and explain in one line why a chat can't see their house.
What I found: [facts]
```

### Can I send it a photo of a panel or a leak?

For a label you can't read, fine. For "is this okay?", no. It can miss the one thing that matters. Crop out the address, faces and anything that shows an alarm.

### A customer smells gas and texts me

Don't text back and forth, and don't let a bot answer. They should leave the house now and call the gas company or 911 from outside. Put that line in your voicemail and your auto-reply.

## Sources

- OSHA: electrical hazards in construction, student workbook: https://www.osha.gov/sites/default/files/2022-01/Electrical%20Hazards%20in%20Construction%20Student%20Workbook.pdf

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, trade publications and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't trade training, safety or legal advice. Your license, your code book and the inspector win.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FTC, trade publications and the sources listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. It teaches AI. It isn't trade training, safety or legal advice. Your license, your code book and the inspector win. Facts checked December 29, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-plumbers-electricians-hvac/what-not-to-ask/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
