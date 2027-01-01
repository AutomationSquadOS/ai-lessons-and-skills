# Have ChatGPT watch a video or listen to a recording

**Lesson page:** [automationsquad.ai/learn/chatgpt/videos-and-audio/](https://automationsquad.ai/learn/chatgpt/videos-and-audio/)  
**Course:** [ChatGPT](../README.md), lesson 13

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to get a summary, a transcript or an answer from a video or a recording.

**Have ready:** a short clip or recording you have permission to share.

## Can ChatGPT watch videos?

Yes, if you upload the file and have a paid plan from Plus up. A YouTube link on its own doesn't work the same way. For that, use Gemini or Gemini Notebook.

| You have | What works | Limit |
| --- | --- | --- |
| A video file | ChatGPT **Work** with GPT-6.3 Astra, on Plus, Pro, Business or Enterprise. It uses the picture and the sound | MP4 or WebM, up to 512 MB |
| A voice note or short call | ChatGPT chat with GPT-6 on **Instant**, on eligible paid plans | 6 minutes a recording |
| A longer recording | ChatGPT **Work** with GPT-6.3 Astra. Split a very long one | 512 MB |
| A YouTube link | Gemini can find a video and sum it up. [Gemini Notebook](https://automationsquad.ai/learn/gemini/notebooklm/) takes a link | Notebook needs captions |
| No paid plan | Gemini, free | 5 minutes of video or 10 of audio |

## Steps

1. **Cut it down first.** Send the ten minutes that matter. A short clip gets a closer look than a long one.
2. **Attach the file.** Choose **+** and add it. Wait until it has finished uploading.
3. **Ask for times.** Say "with the time of each point", so you can jump to it and check.
4. **Ask about one stretch.** "What changes on the screen between 2:10 and 2:40?" That works better than asking about the whole thing again.
5. **Check three of the times.** Open the original and look. Names, numbers and who said what are the usual mistakes.

## Prompt: Turn a recording into notes

Attach the file first. It works for a meeting, a lesson or a walk-through.

```text
Use only the attached recording.
1. Sum it up in five lines.
2. List each decision, with the time it was said.
3. List each task, who took it and by when. Write "not said" if it wasn't.
4. List every name, price and date you heard, with the time, so I can check them.
If you couldn't see or hear a part, say which part.
```

## How to tell it worked

- Each point has a time next to it.
- Three times you checked match the recording.
- It tells you which parts it couldn't see or hear.

## If you get stuck

It uploads but won't answer? Check the model you picked, and leave Temporary chat, where video doesn't work. For audio, try saving the file as WAV.

## More, when you need it

### Can ChatGPT watch a YouTube video?

Not from the link alone. One guide reports that OpenAI's browser extension can answer questions about a video open in your browser, using its captions. Without that, copy the transcript from YouTube and paste it in, or give the link to [Gemini Notebook](https://automationsquad.ai/learn/gemini/notebooklm/).

### Can I upload a video on the free plan?

OpenAI lists full video understanding for paid plans only. In November 2026 a tester on Free got a fair description of a six-second clip, but not of its sound. For a free try, Gemini takes up to five minutes of video.

### Can ChatGPT transcribe audio?

Yes, on eligible paid plans. Take the common formats as a safe choice: MP3, M4A, WAV, FLAC or OGG. It can mix up speakers and mishear names, so check anything you plan to quote.

### What will it miss?

- Very quick moments and fast movement
- Small text on the screen
- People talking over each other
- Parts of a long video, because it may look at only some of it

### Which one should I use for this job?

| Job | Start with |
| --- | --- |
| Notes from a recorded call | ChatGPT Work, or Gemini on a paid plan |
| The main points of a YouTube talk | Gemini Notebook with the link |
| "What did I do wrong in this clip?" | ChatGPT Work with a short clip |
| Live help while you point your phone at something | [Voice with live video](https://automationsquad.ai/learn/chatgpt/voice-and-live-video/) |
| Making a video, not watching one | The [AI video course](https://automationsquad.ai/learn/ai-video/) |

### Can ChatGPT make sound effects or music?

Yes, since December 23, 2026, on every paid plan from Go up. It works in ChatGPT and Codex, on the web and the desktop app. You get sound effects, background sounds, music without singing, or a spoken line in a made-up voice.

**How:** in **Work**, pick higher reasoning. It isn't there on **Instant**. Say what the sound is and when it should play. To fix it, say what to change.

**What it won't do:** songs with words, a named artist's style, a copy of someone's voice, or edits to a recording you upload. Each clip has a hidden watermark, so [OpenAI's checker](https://openai.com/research/verify/) can often tell it came from ChatGPT. Very short clips are harder to spot. OpenAI's help page doesn't say how long a clip can be, or cover using it in paid work.

```text
Make a sound for [a 10-second product clip].
What it is: [soft rain on a window, then one door closing]
When: [rain the whole time, door at 6 seconds]
Mood: [calm]
No music and no voices.
```

### Is it OK to upload a call?

Ask the people on it first. In some places you need everyone's permission to record at all. Leave out calls with health, legal or card details, and check your [training switch](https://automationsquad.ai/learn/chatgpt/privacy-and-deleting/).

## Sources

- OpenAI Help: Analyze uploaded videos: https://help.openai.com/en/articles/20001708-analyze-uploaded-videos-with-video-understanding
- OpenAI Help: File uploads and audio: https://help.openai.com/en/articles/8555545-file-uploads-and-audio
- OpenAI Help: Generating sound in ChatGPT and Codex: https://help.openai.com/en/articles/20001764-generating-sound-in-chatgpt-and-codex
- OpenAI: Sound system card: https://deploymentsafety.openai.com/sound
- Google: Upload and analyze files in Gemini: https://support.google.com/gemini/answer/14903178
- Google: Find and ask about YouTube content in Gemini: https://support.google.com/gemini/answer/16622858
- Google: Add sources to Gemini Notebook: https://support.google.com/gemininotebook/answer/16215270
- AI Toolbox: a test on the Free plan, November 2026: https://www.ai-toolbox.co/chatgpt-management-and-productivity/can-chatgpt-watch-videos-2026

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/chatgpt/videos-and-audio/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
