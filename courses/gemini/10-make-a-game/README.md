# Make a game by describing it

**Lesson page:** [automationsquad.ai/learn/gemini/make-a-game/](https://automationsquad.ai/learn/gemini/make-a-game/)  
**Course:** [Gemini](../README.md), lesson 10

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to turn a game idea into something a friend can play, without writing code.

**Have ready:** one small game idea. Google's two game tools are for people 18 and over.

## Pick one of three

All three run in your browser. Start with Playground if it's open in your country, because it's the shortest way to a game you can share.

| Tool | Pick it if | Where it works | Take it with you |
| --- | --- | --- | --- |
| [Playground](https://playground.google) | You want to type an idea and send friends a link | The US and more than 30 other countries | A link, or the public gallery |
| [Pillowfort](https://labs.google/pillowfort) | You have your own sketch, or want to draw changes on the screen | US, India, Japan, Mexico, Nigeria, Pakistan and the Philippines. A waitlist elsewhere | A link, or the whole project as a ZIP file |
| Canvas in the [Gemini app](https://gemini.google.com) | The other two aren't open to you | Where the Gemini app has Canvas | The code, which you can read and edit |

## Steps

1. **Think small.** One screen, one thing to do, one way to lose. You can add more once that is fun.
2. **Paste the request below.** Change the parts in brackets. In the Gemini app, choose **Canvas** under the message box first.
3. **Answer its questions.** Pillowfort asks about your idea, the player and the look before it starts.
4. **Play it on a phone.** Tap fast, tap the wrong thing, and turn the phone sideways.
5. **Ask for one change at a time.** "Make the jump higher." If something breaks, you know which change did it.
6. **Send it to one friend.** Don't explain anything. Where they get stuck is your next fix.

## Prompt: A first game that stays small

It works as a starting point in all three. The coffee cart is only an example.

```text
Make a small game that works on a phone and a computer.
Idea: [I run a coffee cart. Cups slide along the counter and I tap each one before it falls off.]
The player does one thing: [tap].
You score by: [1 point for each cup].
You lose when: [3 cups fall].
It gets harder by: [speeding up every 10 points].
Look: [warm colors, simple shapes, no real brands].
Show the score, a start button and a play again button.
Explain the rules in one short sentence on the first screen.
Before you build, tell me your plan in five lines and ask me anything unclear.
```

## How to tell it worked

- A friend can start it without your help.
- You can lose, and play again.
- The score is right when you count along.

## If you get stuck

It got worse after a change? Say "undo the last change and keep everything else", then ask again in smaller words.

## More, when you need it

### Is it free?

You can start free in the Gemini app. Google says how much you can make in Playground depends on your Google AI plan, and we found no published numbers. A Tom's Guide writer made games on Playground's free level in October 2026. We found no price for Pillowfort.

### Who can see my game?

In Playground you choose: keep it private, share a link, or publish it to the public gallery. Published games go through a safety check. In Pillowfort, you can let other people make their own copy from your link. Leave out names, photos and anything about a child.

### Can I use my own drawings?

Yes, in Pillowfort. You can upload sketches and art at the start, and Google says it doesn't train its models on them. You can also pause the game and circle what you want changed.

### Can my kid use it?

Playground and Pillowfort are for people 18 and over. You can sit together: your child has the ideas, and you type and stay signed in.

### It works, but it looks flat. What do I ask for?

"Make it look better" leaves the AI guessing. Name the effect. These words are for 3D games. Ask for one or two at a time, because each one gives the phone more work.

| What bothers you | Ask for |
| --- | --- |
| Things seem to float | Soft shadows under every object |
| Everything looks like plastic | Physically based materials, with a different roughness for wood, metal and cloth |
| The light is dull | An environment map, so the sky lights the scene |
| It ends in an empty gray | Fog that matches the sky color |
| Lamps and magic don't glow | Bloom, on the glowing parts only |

```text
Keep the rules, controls, speed and score exactly as they are. Change only the look.
Add [soft shadows under every object] and [fog that matches the sky color].
It still has to run smoothly on an ordinary phone. If an effect slows it down, make it weaker or leave it out, and tell me.
Give me a switch that turns the new effects off, so I can compare.
```

### Can the AI test the game for me?

Ask it to, then play it yourself anyway. Some AI apps can run the game they made and others only read the code, so make it say which one it did.

```text
Before you hand this over, test it.
Play one round that should win and one that should lose.
Also try: tapping very fast, doing nothing, and pressing play again.
Fix the worst problem you find and test that part again.
Then tell me what you tried, what broke, and whether you really ran the game or only read the code.
```

### What makes a good first game?

- Catch or dodge falling things
- A quiz about your town, your family or your shop
- Match the pairs
- A maze with one key and one door
- Stack things until they fall

### Can I sell it?

Read the tool's terms first. We haven't confirmed what each one allows. Don't use a brand, a famous character or music you don't own.

## Sources

- Google: introducing Playground, October 2026: https://blog.google/innovation-and-ai/technology/ai/playground-experimental-gaming-platform/
- Google: Playground in more countries, December 10, 2026: https://blog.google/innovation-and-ai/technology/ai/playground-expansion/
- Google: Pillowfort, December 3, 2026: https://blog.google/innovation-and-ai/models-and-research/google-labs/try-pillowfort/
- Google: Canvas in the Gemini app: https://support.google.com/gemini/answer/16047321?hl=en
- three.js: realistic materials and environment maps: https://threejs.org/docs/#MeshStandardMaterial
- Tom's Guide: a first game in Playground: https://www.tomsguide.com/ai/google-playground-lets-you-create-games-with-no-coding-experience-heres-how-my-first-game-turned-out

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/gemini/make-a-game/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
