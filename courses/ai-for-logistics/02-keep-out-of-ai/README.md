# What to keep out

**Lesson page:** [automationsquad.ai/learn/ai-for-logistics/keep-out-of-ai/](https://automationsquad.ai/learn/ai-for-logistics/keep-out-of-ai/)  
**Course:** [AI for logistics](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to tell which questions are fine for AI and which ones need the rule book.

**Have ready:** nothing. This takes five minutes.

## Not while you're driving. Not even at a red light.

In the US, commercial drivers can't text while driving, and sitting in traffic with the engine on still counts. Typing to a chatbot is typing. So that's rule one. The rest is about what you paste in.

- **Keep out:** license numbers, medical cards, drug tests, bank details, load board logins.
- **Don't trust it for:** hours left, hazmat, weight limits, permits.
- **Fine:** a rate confirmation with names and account numbers taken out, your own costs, an email you're about to send.

## Steps

1. **Try the picker.** It's [on this page](https://automationsquad.ai/learn/ai-for-logistics/keep-out-of-ai/#tool).
2. **Send the request below.** It writes a one-page rule for drivers and the office.
3. **Read it out loud to one driver.** If they laugh at a line, fix it.
4. **Hang it up.** And put a copy in each cab.

## Prompt: Write our one-page AI rule

For drivers and the office.

```text
Write a one-page rule about using AI for a small trucking company. Plain words a tired person can read. No legal language.

About us: [trucks, drivers, office people]. AI tools people use: [list, or "I don't know"].

It must say:
1. Nobody types or reads a chat while driving, and stopped in traffic counts as driving
2. What never goes in: license and medical papers, test results, bank and fuel card numbers, logins, a customer's prices
3. What's fine: emails, rate confirmations with names and numbers taken out, sorting receipts
4. AI never decides hours, hazmat, weight or permits. Say who to call: [name or role]
5. Who checks anything before it goes to a customer: [role]
6. What to do if somebody pasted the wrong thing: tell [role] today, no trouble for saying so

Keep it to one page. End with a line for a name and a date. List anything you had to guess.
```

## How to tell it worked

- It fits on one page.
- Rule one is about driving.
- It names a person to call.

An example written by Automation Squad, not a real result:

```text
Using AI at our company

1. Not while driving. Traffic and red lights count. Park first.

2. Never paste in: anybody's license, medical card or test. Bank or fuel card numbers. Passwords. What a customer pays us.

3. Go ahead: fix an email, read a rate con with the names taken out, sort receipts.

4. Hours, hazmat, weight, permits: ask [NAME], not the phone.

5. [NAME] reads it before a customer does.

6. Pasted something you shouldn't have? Say so today. Nobody's in trouble for that.
```

## If you get stuck

Does somebody already use it in the cab? Set up voice calls only and keep the phone in a mount. Chats wait for the next stop.

## More, when you need it

### What about talking to AI hands-free?

Federal rules let you use a phone hands-free if you can start and stop it with one button from your seat. That covers the phone call. It doesn't mean your head is on the road. Our advice is to leave AI for when you're parked.

### Can I ask it about the rules at all?

Yes, to find them. Ask which part of the federal rules covers your question, then open the real page. The rules are in Title 49, and anybody can read them free at [eCFR.gov](https://www.ecfr.gov/current/title-49). Act on that page, not on the chat.

### How do I turn off training on my chats?

It's a switch in the settings. Here's [where it is in ChatGPT](https://automationsquad.ai/learn/chatgpt/privacy-and-deleting/).

## Sources

- US rule on texting: 49 CFR 392.80: https://www.law.cornell.edu/cfr/text/49/392.80
- FMCSA: phone rules for drivers: https://www.fmcsa.dot.gov/driver-safety/distracted-driving/mobile-phone-restrictions-fact-sheet

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FMCSA, the American Transportation Research Institute, state tax offices and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't legal, tax, safety or financial advice.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the FMCSA, the American Transportation Research Institute, state tax offices and the other sources listed at the end of each lesson. The prompts and examples are ours, the companies and numbers in them are invented, and the prompts have not been run. It isn't legal, tax, safety or financial advice. Facts checked January 1, 2027.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-for-logistics/keep-out-of-ai/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
