# Keep the same character in every clip

**Lesson page:** [automationsquad.ai/learn/ai-video/same-character/](https://automationsquad.ai/learn/ai-video/same-character/)  
**Course:** [AI video](../README.md), lesson 2

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to make one character that looks the same from scene to scene.

**Have ready:** an AI image tool, and a video model that accepts reference pictures.

## Why the face changes

Each new clip starts fresh. The model draws your character again from whatever you gave it this time. So give it the same pictures and the same words every time.

| Method | Use it for | Where it goes wrong |
| --- | --- | --- |
| Reference pictures | The same character in new places and angles | The model guesses if you don't say what each picture is for |
| First and last frame | A shot that must begin and end on exact pictures | A view the frames never show, such as the back, gets invented |
| Saved character | A series. Pictures, name and voice stay together | It works only inside that app |
| Trained character | One face across many still pictures | Needs a lot of photos, so it suits a real person more than a new mascot |
| Extending a clip | One action that has to run longer | Errors build up with each step |
| Several shots in one generation | A short scene with cuts and one look throughout | If one shot fails, you may have to make them all again |

## Steps

1. **Write one fixed description.** Aim for 30 to 60 words. Pick strong colors and one odd detail.
2. **Make the front view.** Whole body, plain background, even light. Make several and pick one.
3. **Make the side and face from it.** Attach the front view and ask to change only the angle.
4. **Compare them side by side.** Check eyes, hair, markings and which hand holds the prop.
5. **Attach the same set to every clip.** Paste the fixed description without changing a word.
6. **Compare each clip with the sheet.** Never only with the clip before it.

## Prompt: Three pictures for a character sheet

Replace the badger with your own invented character.

```text
PICTURE 1
Juno is a small round badger who runs a bakery, with gray fur, one white stripe from nose to neck and big brown eyes. Juno always wears a navy apron and a mustard yellow scarf and always has a wooden spoon in the apron pocket. Soft 3D cartoon style. Front view, whole body. Plain light gray background, bright even light, neutral expression. No text, no labels, no other characters.

PICTURE 2 (attach picture 1)
The same character as in the attached picture. Change only the angle: side view, whole body. Keep the face, colors, outfit and proportions the same. Same background and light.

PICTURE 3 (attach picture 1)
The same character as in the attached picture. Change only the framing: close-up of the face, looking straight ahead. Keep every detail of the face the same. Same background and light.
```

## How to tell it worked

- The colors and outfit match in all three pictures.
- The odd detail is on the same side each time.
- Pictures 2 and 3 were made from picture 1.

## If you get stuck

The face changes when it turns? Add a side picture, or keep the turn smaller.

## More, when you need it

### Then write a scene

This layout names each picture, as Kling asks.

```text
@Image1 shows [name] from the front. @Image2 shows [name] from the side. @Image3 shows the face up close. All three are the same character.

[paste the fixed description]

Place: [where it happens].
Action: [one action].

One continuous shot, no cuts. Keep the face, colors, outfit and proportions the same as in the pictures from start to end.
```

### Which models keep a character best?

| Model | References per request | First and last frame | Extend a clip |
| --- | --- | --- | --- |
| HappyWan | 50 pictures, 10 videos, 10 audio clips, 70 in total | Both, but never together with references | Yes, from the end, the start or both |
| Seedance 2.6 | 30 pictures, 10 videos, 10 audio clips | Both, listed as a separate kind of job from references | Yes, forward or backward, 4 to 30 seconds |
| Seedance 2.6 Flash | 10 pictures, 5 videos, 5 audio clips | Same as Seedance 2.6 | Yes |
| Muse Video 2 | 20 pictures, 5 videos, 5 audio clips | First frame yes. Last frame not stated | Yes. You get only the new part and join it yourself |
| Grok Imagine 1.5 | 14 pictures, plus up to 3 preset voices | First frame together with references. Last frame not stated | Yes, on its own page. We didn't check the limit |
| Kling 4.0 | 10 pictures, 5 videos, 7 saved elements, 3 voices, 15 in total | Both, plus up to 10 keyframes. Keyframes mode takes no references | Up to 2 minutes, marked “coming soon” in the guide |
| Kling 4.5 Preview | None | Both, and no frames in between | Not stated |
| Gemini Omni 1.2 Flash | 6 pictures: up to 3 each for 2 characters. Up to 3 videos | Both, for clips of 3 to 10 seconds | 3 to 10 seconds a time, 30 in total |

### How do I write the description?

| Part | Too loose | Clear enough to repeat |
| --- | --- | --- |
| Age and build | A young man | A man of about 25, tall and thin |
| Hair | Nice dark hair | Black curly hair to the ears, parted on the left |
| Outfit | Work clothes | A mustard yellow jacket with two chest pockets |
| One odd detail | Looks friendly | A round green badge on the left pocket |

### Outfits, props and places

- **Outfits:** make one picture set per outfit, with the same face
- **Props:** name the object in every shot, and the hand that holds it
- **Places:** make one wide, empty picture of the room and attach it too

### Keep the voice the same

A narrator you record yourself avoids the problem.

| Tool | How to keep one voice |
| --- | --- |
| Google Flow | Pick or create a voice and save it with the character |
| Kling 4.0 | Up to 3 voice profiles, each made from 5 to 30 seconds of audio |
| Muse Video 2 | Attach the same clean voice clip of about 10 to 12 seconds wherever that character speaks |
| Omni through Google's developer service | No audio uploads and no voice editing. Add the voice in your editor |

### Can I save or train a character?

| Tool | What you give it | Limits and cost |
| --- | --- | --- |
| Google Flow character | 1 or 2 pictures, a name and a voice | The help page states no maximum number |
| Kling element | 2 to 4 pictures, or a 3 to 8 second video of one character | Free to create. 30 saved without a plan, 50 on Standard, in the version 3.0 guide |
| Higgsfield Soul ID (trained) | 20 to 80 photos of one person | 25 or 30 credits, about $1.23 to $1.48, and a few minutes |
| Higgsfield Element (not trained) | One picture is enough | Tag it in each new clip |

### Fix a character that drifted

| What you see | Likely cause | Try this |
| --- | --- | --- |
| A new face in every clip | No picture attached, or the words changed | Attach the same set and paste the fixed description |
| The face changes when it turns | No side view | Add a side picture, or keep the turn smaller |
| The face melts in fast action | The face is small or blurred | Slow the action, move closer, or cut away |
| The outfit changes | It isn't in the picture, or the scene line mentions other clothes | Use a whole-body picture and remove clothing words from the scene |
| The old outfit keeps coming back | The reference shows too much of it | Make a new set in the new outfit, or crop to the face |
| Two characters swap features | Pictures have no clear owner | Say which picture is whom, and who stands left and right |
| A twin appears | Several views read as several people | Write “all pictures show the same single character”, or attach fewer |
| It gets worse with each extension | Errors are adding up | Cut to a new shot made from the original pictures |

### What does a six-shot story cost?

Our sums at 720p, from the makers' developer prices.

| Model | Price per second | 48 seconds, one take each | With four takes each |
| --- | --- | --- | --- |
| Gemini Omni 1.2 Flash | $0.0695 | $3.34 | $13.34 |
| Muse Video 2 | $0.08 | $3.84 | $15.36 |
| HappyWan | $0.10 | $4.80 | $19.20 |
| Seedance 2.6 Flash | $0.1015 | $4.87 | $19.49 |
| Grok Imagine 1.5 | $0.14 | $6.72 | $26.88 |
| Kling 4.0 | $0.157 | $7.54 | $30.14 |
| Seedance 2.6 | $0.2527 | $12.13 | $48.52 |

### Can I use a real face or a famous character?

Use your own invented character, or a real person who has clearly said yes in writing. A tool letting a famous one through doesn't give you the right to use it.

## Sources

- Kling 4.0 User Guide: https://kling.ai/quickstart/kling-4-model-user-guide
- Kling Element Library guide: https://kling.ai/quickstart/klingai-element-library-3-user-guide
- 4.0 element settings for developers: https://kling.ai/document-api/api/video/4-0/elements.md
- Kling 4.5 Preview: https://kling.ai/feature/kling-4-5-preview
- BytePlus, Seedance 2.6 and 2.5 tutorial: https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seedance-2-5-and-2-6
- 2.5 prompt guide: https://docs.byteplus.com/en/docs/modelark/seedance-2-5-prompt-guide
- Meta, Muse Video 2: https://dev.meta.ai/docs/muse-video
- Its prompting guide: https://dev.meta.ai/docs/skills/muse-video-2-guide.md
- Google, Gemini Omni Flash guide: https://aistudio.google.com/docs/omni
- Google Flow help: https://support.google.com/flow/answer/16935308?hl=en&co=GENIE.Platform%3DDesktop
- Google, Nano Banana image guide: https://aistudio.google.com/docs/image-generation
- Alibaba Cloud, HappyWan guide: https://help.aliyun.com/en/model-studio/happywan-guide
- XAI, reference to video: https://docs.grok.com/developers/model-capabilities/video/reference-to-video
- Midjourney, Omni Reference: https://docs.midjourney.com/hc/en-us/articles/36285124473997-Omni-Reference
- Runway, Gen-4 Image References: https://help.runwayml.com/hc/en-us/articles/40042718905875-Creating-with-Gen-4-Image-References
- Higgsfield, keeping a character consistent: https://higgsfield.ai/blog/keep-ai-character-consistent
- The Scene Makers: https://scenemakers.club/guides/consistent-character-ai-video

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours, and we have not run them.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours, and we have not run them. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/ai-video/same-character/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
