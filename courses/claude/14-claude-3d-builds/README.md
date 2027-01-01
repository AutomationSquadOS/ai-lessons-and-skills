# Design a real object with Claude 3D Builds

**Lesson page:** [automationsquad.ai/learn/claude/claude-3d-builds/](https://automationsquad.ai/learn/claude/claude-3d-builds/)  
**Course:** [Claude](../README.md), lesson 14

**Use it in one minute:** attach [`guide.txt`](guide.txt) to any AI chat and say "start". It walks you through this lesson one step at a time.

---

You will be able to describe a part you need, check the design and get it ready to print.

**Have ready:** a paid Claude plan (Pro, Max or Ultra), a ruler, and one small thing you wish existed. You don't need a printer to design it.

## What it is

3D Builds is a part of Claude that designs solid objects. You say what the thing is for and how big it is. Claude makes a 3D design you can turn around, change and download. It has been in beta since December 21, 2026.

- **Good first builds:** a cable clip, a drawer divider, a wall hook for something light, a phone stand
- **Leave out:** anything that holds up a person, carries mains power, or could hurt someone if it broke

## Steps

1. **Check one setting.** In **Settings**, **Capabilities**, turn on **Create and edit files**. A computer is the easiest place to work, though phones can open designs too.
2. **Measure first.** Write down the size of the space and of whatever has to fit in it. In the video above, most failed prints were a bad fit, not a bad idea.
3. **Send the prompt below.** Add a photo or a quick sketch if you have one. The first design can take several minutes.
4. **Look before you change.** Turn the design around and use **Measure** on the two or three sizes that matter. Compare them with your ruler.
5. **Ask for a change.** Choose **Change**, circle the spot and say what is wrong. To type an exact size, open **Parts**. Earlier versions are kept, so you can go back.
6. **Print a small test piece.** Ask Claude for only the part that has to fit, such as the clip. It costs minutes, not hours.
7. **Download the file.** Open **Build it**, pick your printer and download the 3MF file. Open it in your printer's own program and check the settings and supports there.

## Prompt: Describe the part you need

Fill in the brackets and paste it into a new Claude chat.

```text
Make a 3D Build of [a hook for my headphones].
What it is for: [hangs on the edge of my desk]
It has to fit: [a desk edge 25 mm thick]
It has to hold: [headphones that weigh 300 grams]
How I will make it: [3D printer, normal PLA plastic, bed 220 x 220 mm]
Keep it simple: as few parts as you can, and no screws.
Before you design, ask me for any size you are missing. Don't guess a measurement.
When it is done, tell me which part to print first to test the fit.
```

## How to tell it worked

- Claude asked for a size you forgot, or used every size you gave.
- The sizes in **Measure** match your ruler.
- The small test piece fits before you print the rest.

## If you get stuck

If you get a drawing or a web page and no 3D design, say "Use a 3D Build". You can also open **Your library** in the sidebar, press **+** and choose **3D Builds**.

## More, when you need it

### I don't have a 3D printer. Is it still useful?

Yes. Claude can plan the same object for other materials and give you printable templates, build steps and a shopping list. For a printed part, a local library, a maker space or an online print shop can use the file.

### Can I trust the strength test?

Treat it as an estimate. Anthropic says it looks at one part at a time. It leaves out joints, tipping over and sudden knocks, and doesn't fully count how solid the print is inside.

Have a qualified person check anything that could hurt someone.

### Which file should I download?

| File | Use it for |
| --- | --- |
| 3MF | Your own 3D printer |
| STL | Print shops and older programs |
| STEP | An engineer or another design program. It can still hold details of parts you deleted, so think before you share it |

### Can I start from a file I already have?

Yes. It opens STEP, STL, 3MF and OBJ files. Attach the file and say what to change. A mesh, such as an STL, can't be turned back into a STEP file.

### The part doesn't fit. What do I send?

Send a photo of the part in place, plus what you measured. Then ask for the smallest change.

```text
The test piece doesn't fit. I attached a photo.
I measured: [the gap is 24 mm, the part is 25.5 mm].
It is: [too tight on the left side].
Change only what is needed to fix the fit. Tell me the old size and the new size.
Then give me the small test piece again, not the whole object.
```

### What won't it do?

- Weapons or parts for them, props included
- Characters and designs that belong to someone else
- Team and Enterprise plans didn't have it when we checked
- It uses more of your plan's limit than a normal chat

## Sources

- Anthropic: Introducing Claude 3D Builds: https://claude.com/changelog/design-3d-parts-in-claude
- Anthropic: Get started with Claude 3D Builds: https://support.claude.com/en/articles/19151300-get-started-with-claude-3d-builds
- Anthropic: What 3D Builds is for: https://claude.com/resources/articles/claude-3d-builds
- All3DP: Claude 3D Builds: https://all3dp.com/4/anthropics-new-claude-3d-builds-lets-you-design-simulate-3d-print-via-chat/

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run.

---

This course was written with AI help, using Claude, which Anthropic makes. The facts come from the makers' help pages and named reports, listed at the end of each lesson. The prompts and examples are ours. Where a lesson says "A real run by Claude", Claude ran its prompt once on the date shown. The other prompts have not been run. Facts checked December 25, 2026.

Copied by code from the [lesson page](https://automationsquad.ai/learn/claude/claude-3d-builds/). To suggest a fix, open an issue. Lesson text is licensed [CC BY 4.0](../../../LICENSE-lessons.md): reuse it, keep the credit and the link.
