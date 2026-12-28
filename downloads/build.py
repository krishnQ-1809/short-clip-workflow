"""Rebuild the files in this folder from skills/short-clip-workflow. Run it after every change to the skill.

  python downloads/build.py          write the files
  python downloads/build.py --check  only say whether they are up to date (exit 1 = out of date)
"""
import io, pathlib, re, sys, zipfile

HERE = pathlib.Path(__file__).resolve().parent
NAME = "short-clip-workflow"
SKILL = HERE.parent / "skills" / NAME
ORDER = ["setup", "tools", "idea", "formats", "storyboard", "camera-and-acting", "voice", "build", "ai-video"]


def read(p):
    return p.read_text(encoding="utf-8").replace("\r\n", "\n")


def make_zip(prefix):
    """Claude and ChatGPT want the skill folder inside the zip; Gemini wants SKILL.md at the top."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(SKILL.rglob("*")):
            if p.is_file() and "__pycache__" not in p.parts:
                rel = p.relative_to(SKILL).as_posix()
                rel = "LICENSE.txt" if rel == "LICENSE" else rel
                info = zipfile.ZipInfo(prefix + rel, (2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(info, read(p).encode("utf-8"))
    return buf.getvalue()


def make_chat():
    """Everything in one file, for a chat that has no skills."""
    refs = {p.stem for p in (SKILL / "references").glob("*.md")}
    assert refs == set(ORDER), f"ORDER does not match references/: {refs ^ set(ORDER)}"
    body = re.sub(r"\A---\n.*?\n---\n", "", read(SKILL / "SKILL.md"), flags=re.S)
    parts = ["Follow these instructions for the rest of this chat. Every guide the text mentions is in this same file, "
             "under a heading with its file name.\n", body]
    parts += [f"\n\n<!-- ===== -->\n\n# FILE: references/{n}.md\n\n" + read(SKILL / "references" / f"{n}.md") for n in ORDER]
    for n in ("my-style", "storyboard"):
        parts.append(f"\n\n<!-- ===== -->\n\n# FILE: templates/{n}.md\n\n````markdown\n" + read(SKILL / "templates" / f"{n}.md") + "````\n")
    text = "".join(parts)
    text = re.sub(r"\[([^\]]+)\]\((?!https?:)[^)]+\)", r"\1", text)  # local links lead nowhere in a chat
    return (text + "\n\n<!-- ===== -->\n\n# LICENSE\n\n" + read(SKILL / "LICENSE")).encode("utf-8")


files = {
    f"{NAME}.zip": make_zip(f"{NAME}/"),
    f"{NAME}-gemini.zip": make_zip(""),
    f"{NAME}-chat.md": make_chat(),
}


def same(path, data):
    if not path.exists():
        return False
    if path.suffix != ".zip":
        return read(path).encode("utf-8") == data
    a, b = zipfile.ZipFile(path), zipfile.ZipFile(io.BytesIO(data))
    return {n: a.read(n) for n in a.namelist()} == {n: b.read(n) for n in b.namelist()}


old = [n for n, d in files.items() if not same(HERE / n, d)]
if "--check" in sys.argv:
    print("out of date: " + ", ".join(old) if old else "downloads are up to date")
    sys.exit(bool(old))
for n in old:
    (HERE / n).write_bytes(files[n])
print("wrote: " + ", ".join(old) if old else "nothing to change")
