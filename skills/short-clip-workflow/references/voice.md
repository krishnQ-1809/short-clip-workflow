# Step 3: Voice

Your own voice or an AI voice: the steps are the same.

1. **Choose a voice.** Have three voices read the same line, match their loudness, then let the user pick.
2. **Test two lines:** an ordinary one and the hardest one. Measure the speed.
3. **Estimate the length:** number of words ÷ measured words per second. Fast English narration is often 2.5–3.5. For a language written without spaces, such as Thai, count characters instead, and always measure your own voice. If it runs long, cut the script before you speed up the voice.
4. **Record line by line.** Name files by shot number, so you can redo only the line that failed.
5. **Match the loudness** of every line. A shout may be only slightly louder.
6. **Listen to the whole story,** then ask the user to approve it.
7. **Write down the real time** of every shot and use it instead of the storyboard's estimates.

## Emotion

- **Narrator:** choose the emotion for the scene. Don't change it every sentence.
- **Dialogue:** go all in, in the words as well as the voice.
- **Shouting:** record a real shout. A normal line made louder doesn't sound the same.

## When an AI voice misreads

Change only the spoken side of `{on screen|spoken}`, then redo that line.

| Problem | Try |
|---|---|
| numbers, times, units | write the words: `{7:15\|seven fifteen}` |
| short forms | spell the sound: `{FAQ\|eff ay cue}` |
| one spelling, two sounds | respell it: `{live\|lyve}` |
| words run together | add a comma or start a new sentence |

## Useful ffmpeg commands

Measure loudness:

```bash
ffmpeg -hide_banner -nostats -i line.mp3 -af ebur128=framelog=quiet -f null -
```

Raise or lower it. If you measure -18 and want -21, go down by 3:

```bash
ffmpeg -i line.mp3 -af "volume=-3dB" line-matched.mp3
```

## Rights

Use only voices you have the right to use. Never clone someone's voice without permission.
