# Fix slow Wi-Fi with AI

**Lesson page:** [automationsquad.ai/learn/ai-basics/fix-slow-wifi/](https://automationsquad.ai/learn/ai-basics/fix-slow-wifi/)  
**Course:** [AI basics](../README.md), lesson 14

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to find out why one room is slow, and try the free fixes first.

**Have ready:** a phone, the speed on your internet bill, and 20 minutes. Never give an AI your Wi-Fi or router password.

## Measure first, then ask

"My Wi-Fi is slow" gets you a list of guesses. Three speed tests get you an answer, because they show if the problem is the internet coming in, the router's place, or one old device.

| What you see | Most likely |
| --- | --- |
| Slow everywhere, even beside the router | The provider, the plan or the router itself |
| Fast beside the router, slow in one room | Distance, walls or something in the way |
| Slow on one device only | That device |
| Slow only in the evening | Too many people or neighbors online at once |

## Steps

1. **Test beside the router.** Run any speed test and write down download and upload.
2. **Test in the slow room, then halfway.** Same phone, same test, a minute apart.
3. **Turn the router off and on.** Wait for all its lights to come back, then test again.
4. **Look at where it stands.** Best is the middle of the home, upright, at least two feet off the floor. Keep it away from the microwave, TV, fridge, mirrors and fish tank.
5. **Give the numbers to your AI.** Use the prompt below, and change one thing at a time.

## Prompt: Find the cause from my numbers

Fill in what you know and write "don't know" for the rest.

```text
My Wi-Fi is slow. Help me find the cause before I spend money.

My plan: [300] Mbps. Router: [brand, model, about how old].
Beside the router: [ ] down, [ ] up
Halfway: [ ] down, [ ] up
Slow room: [ ] down, [ ] up
Home: [floors, thick walls, where the router stands]
Devices online at once: [number]. It's worst at: [time]

1. Say which cause fits these numbers best, and which ones they rule out.
2. Give me the free fixes first, one at a time. After each, tell me what to measure and wait.
3. Only if those fail, say what to buy and why that fits my home.

Never ask for my passwords. Don't tell me to reset the router to factory settings or turn off its security.
```

## How to tell it worked

- You know which of the four causes it is.
- You tested again after each change.
- You haven't bought anything yet.

## If you get stuck

Slow right beside the router, even after a restart? Plug a computer in with a cable and test. Still far below your plan? Call the provider and read them your numbers.

## More, when you need it

### 2.4 or 5 GHz?

**5 GHz** is faster and less crowded, but it doesn't reach as far. **2.4 GHz** reaches farther and is slower. If your router shows two names, use 5 GHz for devices nearby and 2.4 GHz for the far room. With one name for both, your device picks.

### Should I buy an extender or a mesh system?

Only when it's fast beside the router and slow far away. An extender or a mesh system spreads the signal. Neither makes a slow plan faster. A cable to the TV, games console or desk computer is often cheaper and works better.

### Can an AI agent log in and fix my router?

Some people show this in videos. We'd leave it out. Your router is the front door to everything in your home, and a wrong setting can lock you out or leave it open. Let the AI explain the setting, and change it yourself.

### What do I say to my provider?

```text
Write what I should say on a call to my internet provider, in under 80 words.
I pay for [speed]. With a cable, right at the router, I get [speed]. I restarted it, and I tested at [times].
Ask them to check the line and the router from their side, and to send someone if it stays slow.
Add three short questions to ask about the cost of a visit, a new router and a credit on my bill.
```

## Sources

- AARP: How to speed up your internet, with FCC tips: https://www.aarp.org/personal-technology/how-to-speed-up-internet/
- Xfinity: Improve your home network: https://www.xfinity.com/support/articles/improve-your-wireless-home-network?linkId=72473988

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-basics/fix-slow-wifi/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
