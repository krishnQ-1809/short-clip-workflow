# Building with AI video

For step 4 when the user chose AI video. Steps 1–3 stay the same: idea, storyboard, voice. Blender, Three.js and the other picture tools aren't needed.

## Who does what

| You | The user |
|---|---|
| write one prompt per shot, ready to paste | generates each shot in the video service |
| say how many seconds to generate and what it costs | picks the best take and downloads it |
| trim, join, add voice, captions and music | approves |

You don't sign in, buy credits or accept terms for the user.

## The order

1. **Finish the voice first.** Its real times decide how long each shot is.
2. **Plan the cost.** Add up the seconds of all shots, allow 2–3 takes each, and tell the user the total before they start.
3. **Make reference pictures** of each main character and place, on a plain background. Let the user approve them. Use the same pictures in every shot, or faces and clothes will change.
4. **Test one shot,** the hardest one. If it doesn't work after 3 takes, make the shot simpler.
5. **Generate the rest** as cheap drafts, then make the final versions.
6. **Trim and join** to the voice.

## Write the prompts

Save them all in `video-prompts.md`, one block per shot:

```
Shot 3 · uses 2.7 s · generate 3 s · 9:16 · references: principal, school gate
Full shot of the principal standing at a school gate in bright sun. Rain made of
small letters falls on him alone. He wrings water out of his tie with a blank
face. Slow push in. Flat cartoon style, thick outlines. No text, no speech.
```

- Order: shot size and subject, one action, place, light, camera move, style.
- One action per shot. Two actions in one prompt usually fail.
- Repeat the same style words and character description in every prompt.
- Write prompts in English unless the service recommends another language.
- Ask for no text and no speech. Add words and captions when you join the shots, because AI video often misspells them, Thai above all.
- Most services have a shortest length. For a 1.5-second shot, generate the shortest clip and trim it.

## Voice

Use one separate voice for the narrator, so it stays the same in every shot. Sound that comes with a video is fine for effects, or for one short line that a character says on screen, if the words are clear.

## Join the shots

Bring every shot to the same size and speed and cut it to the voice time. This removes the clip's own sound. To keep the sound of one shot, save it first as a separate audio file (`ffmpeg -i shot-03.mp4 -vn shot-03.wav`) and mix it in with the effects:

```bash
ffmpeg -y -i shot-03.mp4 -t 2.7 -an -r 30 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1" -c:v libx264 -pix_fmt yuv420p cut-03.mp4
```

List the files in `list.txt`, one `file 'cut-01.mp4'` per line, then join them and add the voice:

```bash
ffmpeg -y -f concat -safe 0 -i list.txt -i voice.wav -map 0:v -map 1:a -c:v copy -c:a aac -shortest joined.mp4
```

Then add captions, music and effects, and do the checks in [build.md](build.md).

## Google Flow

Read on Google's help pages in December 2026. Models and credits change often, so open [Flow Help](https://support.google.com/flow) before you plan.

- **Who can use it:** people aged 18 or over in the supported countries. Thailand is on the list.
- **Free:** 50 credits a day, no carry-over. Free users may not be able to make videos at busy hours, about 14:00–17:00 UTC (21:00–24:00 in Thailand).

| Model | Length | Credits | Notes |
|---|---|---|---|
| Omni Flash 1.2 | 3–10 s, up to 15 s on paid plans | 1 per second at 360p, 3 per second at 720p | best fit for short shots. Draft at 360p first |
| Veo 3.1 Lite | 4, 6 or 8 s | 10 per clip | only 8 s when you use reference pictures |

**Example:** 12 shots of 3 seconds are 36 credits as 360p drafts, or 108 credits at 720p. One take of everything at 720p takes a free user 3 days.

**Steps for the user:**

1. Open a project, click the model name in the prompt box and choose **Video**.
2. Set the tall 9:16 shape, one output, the model and the length.
3. Under **Ingredients**, add the reference pictures. To start from an exact picture, use **Frames** instead.
4. Paste the prompt for the shot and generate.
5. Download the best take and name it by shot number: `shot-01.mp4`.

**Good to know:**

- In project settings, "Return silent videos" still gives the picture when the sound fails.
- Every video carries an invisible SynthID mark. The visible mark can be switched off in the profile menu in most countries.
- Flow won't make videos of famous people.
- Google says it doesn't claim ownership of what users make, but its terms still decide what is allowed. Check them before commercial use, and use the app's AI label when posting.
