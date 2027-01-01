# Edit and make videos with Claude Code

**Lesson page:** [automationsquad.ai/learn/claude-code/make-videos/](https://automationsquad.ai/learn/claude-code/make-videos/)  
**Course:** [Claude Code](../README.md), lesson 6

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to cut, caption and animate video by asking for it.

**Have ready:** Claude Code set up, a short talking video, and a copy of it stored somewhere else.

## Which tool for which job

Claude Code can't watch or hear a video. It looks at still pictures and reads a transcript, so you must judge movement and sound. Use ffmpeg to change footage you have. Use Remotion or HyperFrames to make something that was never filmed.

| Route | Best for | License | Watch out for |
| --- | --- | --- | --- |
| ffmpeg | Cuts, vertical crops, sound level, smaller files | Free, open source | No preview. You judge the finished file |
| Whisper plus ffmpeg | Captions and transcripts | Free, MIT | Large speech models want up to about 10 GB of graphics memory |
| Remotion | Titles, charts and explainers, with a preview in your browser | Free up to 3 people | A larger company has to pay |
| HyperFrames, by HeyGen | The same jobs, made as a web page | Free, Apache 2.0 | Voice and music may come from HeyGen, after a sign-in |

## Steps

1. **Make a folder with three folders inside.** Name them originals, work and exports. Put a copy of your video in originals.
2. **Install ffmpeg.** Mac: `brew install ffmpeg`. Windows: `winget install Gyan.FFmpeg`. Ubuntu: `sudo apt install ffmpeg`.
3. **Open the folder in Manual mode.** Ask "Look at the video in originals. Tell me its length, size and loudness. Change nothing."
4. **Paste the prompt below.** The [planner](https://automationsquad.ai/learn/claude-code/make-videos/#tool) writes a longer version for your job.
5. **Read the cut list, then say yes.** Remove any cut that would spoil a deliberate pause.
6. **Watch the whole result with sound.** Give fixes by time: "At 0:42 the word Friday loses its end. Start that cut 0.2 seconds later."

## Prompt: Cut the long pauses

Change the file name. The rules in it protect your original.

```text
Rules for this session:
- originals/ is read-only for you. Never change, move or delete anything in it.
- Put test files in work/ and finished files in exports/, always with a new name.
- Ask before you install anything, upload anything or use a paid service.
- Show me the plan before you render. Make a short sample first.
- After each export, report length, pixel size and file size, look at three stills, and tell me what you could not check.

The job:
Find pauses longer than 0.7 seconds in originals/[file].mp4. List them with times and wait for my OK. Then cut picture and sound together, leaving 0.2 seconds around each sentence. Check that both end at the same time.
```

## How to tell it worked

- Picture and sound are the same length. Ask Claude for both numbers.
- No word lost its first or last sound.
- The original still opens and plays.

## If you get stuck

Lips drift away from the words? Only the sound was shortened. Ask Claude to cut both tracks with the same list.

## More, when you need it

### Can you give me more jobs to copy? Captions

```text
Transcribe originals/[file].mp4 on this computer and save captions as an .srt file. Show me the text and flag names, prices and web addresses. After I correct it, burn the captions in: white, dark edge, two short lines at most, above the bottom fifth. Keep the .srt file too.
```

### A vertical version

```text
Make a 1080x1920 version of originals/[file].mp4. First show me three stills with the crop drawn on them. If the crop would cut a face or text, fit the whole picture with bars. Wait for my choice.
```

### An animated chart

This needs Remotion or HyperFrames.

```text
Make an 8 second animated bar chart, 1920x1080, 30 frames a second. Title: "[title]". Data: [label 12, label 18, label 31]. Start every bar at zero and use a zero baseline. Show the exact number on each bar. Source line: "[source]". Hold the finished chart for 3 seconds.
```

### Can I do this in a chat, without Claude Code?

Yes, on a Team or Enterprise plan. Claude Motion makes short animations from your text, charts and pictures. In a chat, press **Output**, choose **Motion**, and say who will watch and how long it should be.

You can add your own clips, up to 60 seconds from each, then trim and caption them. An animation can be five minutes long and downloads as an MP4 or GIF. It doesn't create realistic footage or people.

When we checked on December 29, 2026, Anthropic didn't list it for Free, Pro, Max or Ultra. On those plans, use the steps above.

### Is Remotion free?

For one person, a team of up to 3 and most nonprofits, yes. Everyone in the company counts, even people who never open it.

| Who you are | Remotion a month | Remotion a year | HyperFrames |
| --- | --- | --- | --- |
| One person, or a team of 3 | $0 | $0 | $0 |
| 4 people, 1 makes videos | $25 | $300 | $0 |
| 20 people, 2 make videos | $50 | $600 | $0 |
| 4 or more people, and an app makes videos automatically | $100 or more | $1,200 or more | $0 |
| Most nonprofits, any size | $0 | $0 | $0 |
| Government or a school | Ask for permission | Ask for permission | $0 |

### How do I add Remotion or HyperFrames?

These are Remotion's two lines. You need Node.js first. For HyperFrames, use `heygen-com/hyperframes` and `hyperframes@hyperframes` instead.

```text
claude plugin marketplace add remotion-dev/claude-code-plugin
claude plugin install remotion@remotion
```

### What can Claude check, and what must I judge?

| Part of the video | What Claude can do | What you must judge |
| --- | --- | --- |
| Words spoken | Read a transcript with times | Names, prices and accents the transcript got wrong |
| Picture | Look at the stills it saved | Movement, flicker and anything between two stills |
| Sound | Measure loudness and find silent parts | Tone, clicks, clipped words, music that fits |
| Length, size, shape | Measure exactly | Nothing. Let it report the numbers |

### How long does it take?

Published times vary with the computer and the job.

| Job | Time | Who measured it |
| --- | --- | --- |
| Cut a 3:47 talk to about a minute, with captions and a title, using ffmpeg | 8 min 8 s, first-time downloads included | Synthesys, which sells a rival editor |
| Cut pauses, crop, caption and level a 36 second clip | 3.1 to 3.6 min with a full checklist | RepoSquare |
| Make a 15 second launch video | About 12 min | HeyGen |

### Something went wrong

| What you see | Likely cause | What to ask for |
| --- | --- | --- |
| No such filter: 'subtitles' | This ffmpeg was built without the caption part | On a Mac, install ffmpeg-full and use its full path |
| Lips drift away from the words | Only the sound was shortened, or the phone recorded a changing frame rate | “Convert a copy to a steady 30 frames a second, then cut both tracks with the same list” |
| Pauses are still there | It cut by caption times, not by sound | “Use silencedetect, then run it again on the result” |
| Captions are late after a cut | They were made from the uncut video | “Transcribe the finished cut again” |
| Captions are tiny or cover a face | You gave no size or position | Say where, how large and how many lines. Ask for a still first |
| The graphic is a frozen picture | In HyperFrames, the animation wasn't registered | “Run npx hyperframes check and fix what it reports” |
| Claude can't find the Remotion or HyperFrames command | The plugin was added while Claude Code was open | Type /reload-plugins or start a new session |
| It says done, but the file is wrong | It checked the plan and not the file | “Measure the exported file and show me three stills from it” |

## Sources

- Anthropic: Get started with Claude Motion: https://support.claude.com/en/articles/17454997-get-started-with-claude-motion
- Tools reference: https://code.claude.com/docs/en/tools-reference
- Permission modes: https://code.claude.com/docs/en/permission-modes
- Checkpointing: https://code.claude.com/docs/en/checkpointing
- License FAQ: https://www.remotion.dev/docs/license/faq
- Pricing: https://www.remotion.dev/docs/license/pricing
- Terms: https://www.remotion.dev/docs/terms
- License text: https://github.com/remotion-dev/remotion/blob/main/LICENSE.md
- Agent skills: https://www.remotion.dev/docs/ai/skills
- Claude Code setup: https://www.remotion.dev/docs/ai/claude-code
- Claude Code plugin: https://github.com/remotion-dev/claude-code-plugin
- HyperFrames project page: https://github.com/heygen-com/hyperframes
- Claude Code guide: https://hyperframes.heygen.com/guides/with-claude-code
- Comparison with Remotion: https://hyperframes.heygen.com/guides/hyperframes-vs-remotion
- HeyGen connector: https://help.heygen.com/en/articles/18991499-what-is-heygen-mcp-and-how-to-use-it
- Higgsfield connector: https://higgsfield.ai/mcp
- License and legal notes: https://ffmpeg.org/legal.html
- Whisper: https://github.com/openai/whisper
- Ffmpeg package for Mac: https://github.com/Homebrew/homebrew-core/blob/HEAD/Formula/f/ffmpeg.rb
- Ffmpeg package for Windows: https://github.com/microsoft/winget-pkgs/tree/master/manifests/g/Gyan/FFmpeg
- Recommended upload settings: https://support.google.com/youtube/answer/1722171?hl=en
- Claude video editing test: https://synthesys.io/blog/claude-video-editing/
- Editing test with numbers: https://reposquare.com/edit-video-with-claude-code/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours, and we have not run them.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours, and we have not run them. Facts checked December 26, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/claude-code/make-videos/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
