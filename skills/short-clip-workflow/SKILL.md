---
name: short-clip-workflow
description: "Plan and make narrated vertical short clips (Reels, TikTok, Shorts) step by step: idea, one storyboard file, voice, build, check. Covers one-episode stories, funny rule lists ('5 rules of...') and world-rule stories ('In this town...'). Reads the user's own style from my-style.md and works with any video tool and any narration language. Checks and recommends the tools to install first. Use for tool setup, clip ideas, short scripts, storyboards, making a short or reel, and captions. Thai requests: 'เสนอไอเดียคลิป', 'คิดเรื่อง', 'เขียนบท', 'ทำ storyboard', 'ทำคลิปสั้น', 'แคปชัน', 'ตั้งไฟล์ my-style.md', 'ต้องลงโปรแกรมอะไรบ้าง', 'ทำด้วย Google Flow', 'วิดีโอ AI'."
license: MIT
---

# Short Clip Workflow

Make a narrated vertical short, from idea to finished file.

**The one rule to remember:** this skill decides how the work is done. The style belongs to the user and lives in `my-style.md`.

## Know where you are running

This skill works in any assistant that reads skills. Check what you can do here before you promise anything:

- **You can run commands and save files on the user's computer** (Claude Code, Codex, Antigravity and similar): do every step.
- **You can't** (a chat on the web or a phone): do idea, storyboard, script, caption and video prompts in full, and give each file as a download or a copyable block. Keep the user's style in the chat, and ask them to save `my-style.md` and attach it next time. Explain tool installs and `ffmpeg` commands for the user to run. If you can run scripts in the chat, use `caption_check.py`; otherwise check the caption by hand against [storyboard.md](references/storyboard.md).

Never say you installed, rendered or saved something you couldn't.

## Every time you start

1. Look for `my-style.md` in the user's project.
2. If it is missing, copy [templates/my-style.md](templates/my-style.md) there.
3. If its tools section names no path yet, do step 0 first: read [setup.md](references/setup.md), recommend tools that fit the user (free ones first), and install what they agree to.
4. Then help the user fill in the rest. Ask at most 3 questions at a time.
5. For an empty field, use the default from the guides and say so. Never guess the user's style.

Talk to the user in their language. The files in `templates/` are in Thai because people read and fill them in. For a user who doesn't read Thai, translate the headings and keep their order. Write the script in the narration language set in `my-style.md`.

## The steps

| # | Step | Read first | Done when |
|---|---|---|---|
| 0 | Tools (first time only) | [setup.md](references/setup.md), [tools.md](references/tools.md) | the tools are tested, or the user chose to wait |
| 1 | Idea | [idea.md](references/idea.md), [formats.md](references/formats.md) | the user picks a story |
| 2 | Storyboard | [storyboard.md](references/storyboard.md), [camera-and-acting.md](references/camera-and-acting.md) | **the user approves** |
| 3 | Voice | [voice.md](references/voice.md) | **the user approves** |
| 4 | Build | [build.md](references/build.md). For AI video, also [ai-video.md](references/ai-video.md) | every shot is rendered |
| 5 | Check and deliver | [build.md](references/build.md), "Check before you deliver" | every item passes |

Read a guide when you reach its step, not all of them at the start.

## Rules for every step

- **Two approvals are enough:** the storyboard and the voice. After that, work through to the end and report the weak spots.
- **The storyboard is the only plan.** Don't rewrite it into a second file.
- **The voice is the clock.** Everything on screen is tied to a spoken word.
- **Change one thing at a time,** then show the same moment again. Never overwrite an approved file.
- **Ask before spending money,** such as AI voice or video credits. Say the price.
- **Don't copy** other people's scripts, characters or videos. Learn only structure and pacing.
- **Facts need a source.** Say which parts are made up.
- **Real people need to give permission.** Don't invent wrongdoing by real people or organisations.
