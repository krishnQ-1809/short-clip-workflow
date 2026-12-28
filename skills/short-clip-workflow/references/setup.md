# Step 0: Set up the tools

If you can't run commands on the user's computer, still recommend the tools, then guide the user through the commands one at a time and ask what they see.

Do this once, right after the skill is installed or the first time it runs in a project. Assume the user has never installed anything. Use plain words and explain what each tool is for in one line.

## 1. Recommend, don't list

Read [tools.md](tools.md). Ask in one message: what the clip should look like, whose voice it should have (their own or AI), and which apps the user already knows. Then check the computer yourself:

```bash
# Windows
powershell -NoProfile -Command "Get-CimInstance Win32_VideoController | Select-Object Name; [math]::Round((Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory/1GB)"
# macOS
system_profiler SPHardwareDataType SPDisplaysDataType
```

Recommend one main tool and at most one alternative, and say why it fits this user and this computer. Recommend one voice in the same way. **Free tools first, in the look the user asked for.** The user makes the final choice. An app they already know and like beats your recommendation.

Every path needs ffmpeg and Python 3, except script only, which needs nothing to install.

## 2. Check what is already there

Check only what the chosen path needs:

```bash
ffmpeg -version
python --version
node --version
blender --version
```

- On macOS and Linux, try `python3` too.
- On Windows, `python` may only open the Microsoft Store. That means it is not installed.
- Apps such as Blender and Godot are often installed but not on the PATH. Look in the apps folder before you say one is missing.

## 3. Show the list and ask once

Show one short table: tool, what it is for, free or paid, already installed or missing. Say which ones are needed now and which can wait. Then ask for one yes for the whole list.

Install only what the user agreed to. Don't add extras.

## 4. Install

Use the commands in the "Install" part of [tools.md](tools.md).

- On Linux, use the system's package manager.
- If `winget` or `brew` is missing or fails, give the link to the tool's official website and guide the user through it. Never download from anywhere else.
- The user types passwords, clicks permission windows, accepts licences and signs in. You don't.
- Before suggesting a paid service or a tool with licence limits for companies, check its current price or licence on its own site.

## 5. Prove it works

1. Run the check commands again. If a new tool isn't found, open a new terminal or restart the assistant's app, because the old one doesn't know the new path yet.
2. Make a one-second test file:

```bash
ffmpeg -y -f lavfi -i color=c=black:s=1080x1920:d=1 setup-test.mp4
```

3. Render one small still with the main tool, such as a cube with a light.
4. Delete the test files.

Report in one short table: works, or not yet and what to do next. Never say a tool works before you have run it. For an app you can't run yourself, ask the user to open it once.

## 6. Write it down

Fill in the tools section of `my-style.md`: what is installed and which path was chosen. Next time, read that instead of asking again. Check again only when a tool fails or the user changes path.

## If the user says no, or something won't install

Don't stop the work. Idea and storyboard need no tools, so carry on with those. Remind the user once, before the voice step, what is still missing.
