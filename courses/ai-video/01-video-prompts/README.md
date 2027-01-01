# Write AI video prompts that work

**Lesson page:** [automationsquad.ai/learn/ai-video/video-prompts/](https://automationsquad.ai/learn/ai-video/video-prompts/)  
**Course:** [AI video](../README.md), lesson 1

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to describe one shot so a video model makes what you had in mind.

**Have ready:** any AI video app. Google Flow gives free users 50 credits a day, though free videos may be off from about 9 AM to noon Eastern. We [compare the others here](https://automationsquad.ai/ai-video/).

## The six parts of a prompt

Say who, what they do, where, how the camera moves, where the light comes from and what we hear. One shot, one action, one camera move.

| Part | Ask yourself | Weak | Better |
| --- | --- | --- | --- |
| Subject | What would I notice first? | a woman | a florist in a gray sweater, sleeves rolled up |
| Action | What changes between start and end? | working with flowers | ties a string around one bunch of tulips |
| Place | Where, and what is behind them? | in a shop | at a wooden bench, buckets of flowers behind |
| Camera | How close, and does it move? | dynamic shot | waist-up shot, slow push-in |
| Light | Where does it come from? | beautiful light | soft daylight from a door on the right |
| Sound | What do we hear? | nice audio | string pulled tight, quiet street outside. No music |

## Steps

1. **Pick one moment.** "A baker lifts a tray of bread" is a shot. "My bakery" isn't.
2. **Paste a prompt from this page.** Change the object, place and colors to yours.
3. **Set shape and length in the app.** On Gemini Omni, the length setting beats the length in your prompt.
4. **Make two takes.** The same prompt gives a different clip each time.
5. **Change one thing.** Fix the camera, or the light, or the action. Then run it again.

## Prompt: A product shot on a plain background

It leaves room on the right for your words.

```text
Close-up of a matte green ceramic mug on a pale wooden table. Steam rises slowly from the mug. The camera slowly pushes in. One soft lamp from the left, plain cream wall behind. Quiet room tone, no music. 6 seconds, one shot, no cuts. Leave the right third of the frame empty.
```

## How to tell it worked

- There is one shot, with no cuts.
- The camera moves the way you asked.
- The empty space is where you wanted it.

## If you get stuck

It cuts when you wanted one shot? Add "single continuous shot, no scene cuts".

## More, when you need it

### More prompts for products

```text
Top-down shot of two hands on a gray desk. The hands press the lid of a white lunch box until it clicks shut. The camera stays still. Bright, even daylight. Sound: one clean click, then quiet. 5 seconds, one shot, no cuts.

Macro shot of thick wool yarn being pulled slowly through a loom. The threads tighten one row. The camera slides slowly from left to right. Low light from the side so every fiber casts a small shadow. Sound: soft wooden tap. 6 seconds, one shot.

Medium shot of a hiker in a yellow rain jacket on a wet forest path. The hiker pulls a folded gray tarp from a small backpack and shakes it open. The camera follows from behind at walking speed. Flat, cloudy light. Sound: rain on leaves, fabric snapping open. 8 seconds.
```

### Prompts for food and restaurants

```text
Close-up of a wide bowl of tomato soup on a dark table. A hand drops three basil leaves onto the soup, and they settle on the surface. The camera pushes in slowly from a low angle. Warm lamp from behind, so the steam is visible. Sound: a spoon set down, quiet dining room. 6 seconds.

Medium shot of a cook in a white jacket at a busy stove. The cook tosses vegetables once in a steel pan, and a short flame rises. Handheld camera, slight shake. Bright kitchen lights, orange glow from the flame. Sound: sizzle, metal on metal. 5 seconds.

Wide shot of a small corner cafe at dusk, seen from across the street. The lights inside switch on one after another, left to right. The camera stays still. Deep blue sky, warm yellow windows, wet pavement. Sound: light street noise, a door bell. 8 seconds.
```

### Prompts for property

Start from your own photo, so the video shows the real place.

```text
Use the attached photo as the first frame. The camera moves forward slowly at eye level toward the window. The curtains move a little in a light breeze. Keep every wall, window, floor and piece of furniture exactly as in the photo. Add nothing to the room. Sound: quiet room tone. 6 seconds, one shot.

Use the attached photo as the first frame. The camera moves slowly toward the front door at eye level. Tree leaves move gently. Keep the building, garden and neighboring houses exactly as in the photo. Sound: light wind, birds. 6 seconds, one shot, no cuts.

Wide shot of a quiet tree-lined street in early autumn. A cyclist in a red coat rides slowly from left to right. The camera stays still. Low afternoon sun, long shadows on the pavement. Sound: bicycle wheels, distant voices. 6 seconds. No readable signs.
```

### Prompts for local services

```text
Close-up of the pipe under a kitchen sink. A drop forms at the joint, grows and falls into a metal bowl. The camera stays still. Cool light from an open cupboard door. Sound: one drop hitting metal, then silence. 5 seconds.

Medium shot of a glass shower door covered in soap marks. A hand in a blue glove pulls a rubber blade down the glass once, and a clear stripe appears. The camera stays still. Bright bathroom light. Sound: rubber squeak on wet glass. 6 seconds.

Use Image 1 as the first frame and Image 2 as the last frame. The long grass gets shorter row by row until the lawn is neat. The camera stays in the same place. Keep the fence, the trees and the house the same. Sound: a distant mower. 8 seconds.

Medium shot of a hairdresser with short gray hair standing behind a client in a black cape. The hairdresser lifts a section of hair and combs it straight. The camera orbits slowly to the right. Soft daylight from a front window. Sound: comb, low voices. 6 seconds.
```

### Prompts for social ads

```text
Low-angle shot of a tall stack of paper forms on an office desk. The stack tips and falls toward the camera, and paper fills the frame. The camera stays still. Bright office light. Sound: a short rush of paper, then silence. 4 seconds, vertical 9:16.

Close-up of a shop owner in a denim apron standing at a wooden counter. The shop owner looks into the camera and says: "We open at seven, and the first coffee is on us." The camera stays still. Soft daylight from the left. Quiet shop sounds, no music, no subtitles. 6 seconds, vertical 9:16.

Wide shot of a plain sage green wall with the shadow of a plant on it. The leaves of the shadow sway slowly. The camera stays still. Warm late sun from the right. Soft, slow music. 5 seconds. Leave the center empty for a logo. No text.
```

### Prompts for explainers

```text
Top-down shot of a white table with twelve wooden blocks scattered on it. The blocks slide together and form a neat square. The camera stays still. Bright, even light, soft shadows. Sound: light wooden clicks. 6 seconds, one shot.

Paper cut-out animation in flat orange and navy shapes, no photographic elements. 0-3 seconds: a paper envelope opens. 3-6 seconds: a letter slides out and unfolds. 6-9 seconds: the letter folds into a paper plane and flies out of frame to the right. The camera stays still. Sound: paper rustling. No text.

Medium shot from behind of a person at a desk by a window at dusk. The person closes a laptop and leans back in the chair. The camera slowly pulls back. A desk lamp glows on the right. Quiet room tone, no speech, no music. 8 seconds. The laptop screen can't be seen.
```

### Let a chatbot write the first draft

Then cut anything you can't picture.

```text
Turn my idea into one video prompt for [model name], [8] seconds long.
Use one shot, one action and one camera move. Cover who, what they do, where, camera, light and sound.
Describe only what a camera can see or a microphone can hear. No real people, brands or famous characters.
Ask me up to three questions first if something is missing.
My idea: [write it here]
```

### Camera words, in plain English

| Write this | What the viewer sees | Good for |
| --- | --- | --- |
| Wide shot | The whole place, with the person small | Opening a video, showing a shop or house |
| Medium shot | A person from the waist up | Work, talking, demonstrations |
| Close-up | A face or one object fills the frame | Feeling, or a product |
| Macro shot | Tiny detail, larger than life | Food, fabric, skin, jewelry |
| Low angle | We look up, so the subject seems bigger | Tools, buildings, confidence |
| Top-down shot | Straight down onto a surface | Recipes, packing, how-to steps |
| Locked-off camera | The frame doesn't move at all | Talking, before and after, end cards |
| Slow push-in or dolly in | We move closer | Building interest in one thing |
| Pull back | We move away and see more | A reveal or an ending |
| Tracking shot | The camera travels with the subject | Walking, driving, deliveries |
| Orbit or arc shot | The camera circles the subject | Products and finished work |
| Crane shot | The camera rises or drops | The outside of a building |
| Shallow depth of field | Sharp subject, soft background | Hiding a messy room |
| Rack focus | Sharpness moves from one thing to another | Linking a problem to its fix |

### Turn a photo into video

Your picture already shows the look. Describe only what happens next.

```text
Use this picture as the first frame. [The person] [does one thing]. The camera [stays still / slowly pushes in]. [One small background movement, such as leaves or steam]. Keep the face, clothes, product and background the same as in the picture. One continuous shot. Sound: [natural sounds]. No music.
```

### Make someone speak

Keep it short. Our rule is two words a second.

```text
The mechanic looks at the camera and says in a calm, friendly voice: "Your bike will be ready by five."
No other speech. No music. No subtitles.
```

### What changes from model to model?

| Model | Layout | Spoken line | To leave something out |
| --- | --- | --- | --- |
| Gemini Omni 1.2 Flash | Plain sentences. Add “single continuous shot”, or it may cut | Say who speaks, or “No dialogue” | Short notes work: “No extra sound effects” |
| Veo 3.1 | Camera, subject, action, setting, style | Words in quotes. Label sounds SFX: and Ambient noise: | Describe the scene without it, such as an empty street |
| Kling 4.0 | Picture roles, overall look, timed events, audio | Quotes, plus age, tone and speed of the voice | Only two are needed: no subtitles, no background music |
| Seedance 2.5 | One-sentence summary, then shots or whole-second times, then notes | Name, feeling, then the words | Works for subtitles and sound |
| Muse Video 2 | One idea per clip in natural wording. Name every prop | Each line in quotes with its speaker, once | “No speech” works. Naming an unwanted object can make it appear |
| Runway Gen-4.5 | Shot type, subject, action, place, then details | Not covered in the two guides we read | Not covered either. Describe what you do want |

### Fix a bad result

| What you see | Change this |
| --- | --- |
| It cuts when you wanted one shot | Add “single continuous shot, no scene cuts”. On Runway, try a longer clip first |
| The camera drifts | Write “locked-off camera, perfectly still”, and remove words like “dynamic” |
| Music you didn't ask for | Write “natural sounds only, no music”. If it stays on Seedance, list the related words too: score, melody, instrumental |
| Subtitles appear | Add “no subtitles” and say each line once. Check that your reference video has none |
| Eyes glow or stare | Use calmer feeling words. Seedance lists this as a known problem with very strong emotions |
| The wrong person speaks | Give each line its own sentence with the speaker's name and clothes |
| The action is rushed | Fewer actions, or more seconds |
| Part of the story is missing | Too much in one time range. Split it |
| A sign or label is misspelled | Give the exact words in quotes, and say where they go. For must-be-right text, use your editor. Meta says spelling can still drift |
| An edit changed everything | Ask for one change, then add “Keep everything else the same” |
| Odd patterns in grass or leaves | On Seedance, shrink the reference picture to the size of the video |
| Two copies of one person | State the number: “exactly one person in the shot” |

### A shot list for a 30 second ad

An invented bike repair shop. The order is problem, arrival, work, proof, result, next step.

| Time | What we see | Camera | Sound and voice |
| --- | --- | --- | --- |
| 0-5 s | A bike with a slack chain leans on a wall in light rain | Close-up, still | Rain, one creak. Voice: “Your bike has been sitting there since spring.” |
| 5-10 s | A mechanic in a red apron lifts the bike onto a stand | Medium shot, slow push-in | Metal clamp. Voice: “Bring it in before ten.” |
| 10-15 s | Hands fit a new chain onto the gears | Macro shot, still | Chain clicks. Voice: “We check the brakes, gears and tires.” |
| 15-20 s | The mechanic spins the wheel once and watches it run straight | Low angle, still | Smooth whir. No voice |
| 20-25 s | A rider in a green coat rolls out of the shop into sun | Wide shot, camera tracks alongside | Tires on wet road. Voice: “Ride it home the same day.” |
| 25-30 s | Plain wall with a bike shadow, center left empty | Wide shot, still | Voice: “Book your repair online.” Add your name, address and price in the editor |

### What are the rules before I post?

- Get written permission before you use someone's face or voice
- Leave out other companies' logos and famous characters
- Don't show a dish, room or result you can't deliver
- Ads shown in New York must say when a performer is AI-made
- Many free plans don't allow business use

## Sources

- Google, Gemini Omni Flash guide: https://aistudio.google.com/docs/omni
- Google, Gemini deprecations: https://aistudio.google.com/docs/deprecations
- Google Cloud, Veo 3.1 prompting guide: https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1
- Google Flow help: https://support.google.com/flow/answer/16526234?hl=en
- Kling 4.0 User Guide: https://kling.ai/quickstart/kling-4-model-user-guide
- Kling 4.5 Preview: https://kling.ai/feature/kling-4-5-preview
- BytePlus, Seedance 2.5 prompt guide: https://docs.byteplus.com/en/docs/modelark/seedance-2-5-prompt-guide
- Meta, Muse Video 2 prompting guide: https://dev.meta.ai/docs/skills/muse-video-2-guide.md
- Runway, text to video prompting: https://help.runwayml.com/hc/en-us/articles/42460036199443-Text-to-Video-Prompting-Guide
- Image to video prompting: https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide
- OpenAI, Sora discontinuation: https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation
- Cooley: https://www.cooley.com/news/insight/2026/2026-01-29-new-york-enacts-synthetic-performer-disclosure-law-for-advertisements-including-those-using-generative-ai
- Finnegan: https://www.finnegan.com/en/insights/ip-updates/us-copyright-office-ai-prompts-alone-provide-insufficient-control-over-expression-to-protect-ai-generated-content.html

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours, and we have not run them.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours, and we have not run them. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-video/video-prompts/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
