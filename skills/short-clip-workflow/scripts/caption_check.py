#!/usr/bin/env python3
"""
caption_check.py - check a caption for a Reel, TikTok or Short, and show what the feed shows
before "... more".

Adapted from caption.py in Jakeschincariol/instagram-agent-skill (MIT License).
Works with any script: width counts visible characters, so marks that sit on a letter count as zero.
The call-to-action patterns in ASKS are English and Thai. Add your own language there.

The ~125-character cut is approximate (device, font, line breaks). Use --cut to test a tighter one.

Usage
  python caption_check.py caption.txt
  python caption_check.py caption.txt --keywords "short story,rain"
  python caption_check.py - < caption.txt
  python caption_check.py caption.txt --json
Exit code 0 = READY, 1 = REVIEW or FIX.
"""
import argparse
import json
import re
import sys
import unicodedata

LIMIT = 2200            # Instagram's hard limit (TikTok allows more; 2,200 keeps one caption for both)
CUT = 125               # roughly where the IG feed cuts to "... more"
HASHTAG_LIMIT = 5       # Instagram's cap per post/reel since 18 Dec 2025

TAG_RE = re.compile(r"(?:^|\s)(#[^\s#]+)")
LINK_RE = re.compile(r"https?://\S+|\bwww\.\S+|\b[a-z0-9-]+\.(?:com|co|io|net|org|ai|app|th)/\S*", re.I)
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿←-⇿]")
DIGIT_RE = re.compile(r"\d")
LATIN_NAME_RE = re.compile(r"\b[A-Z][A-Za-z]{2,}\b")

# one call to action per caption
ASKS = [
    (re.compile(r"\bcomment|\breply\b|tell me|คอมเมนต์|เมนต์|พิมพ์.{0,20}ไว้|ตอบ.{0,10}ใต้|ใต้คลิป", re.I), "comment"),
    (re.compile(r"\bvote\b|\bpick (?:one|a side)\b|โหวต|เลือกข้อ", re.I), "vote"),
    (re.compile(r"\bfollow\b|กดติดตาม|ฟอลโลว์|ติดตามตอนต่อไป", re.I), "follow"),
    (re.compile(r"\bsave (?:this|it)\b|กดเซฟ|เซฟไว้|บันทึกไว้", re.I), "save"),
    (re.compile(r"\bshare (?:this|it)\b|send (?:this|it) to|\btag (?:a|your|someone)\b|แชร์|ส่งให้เพื่อน|แท็กเพื่อน", re.I),
     "share/tag"),
    (re.compile(r"link in (?:my |the )?bio|ลิ[ง้].{0,3}์ในไบโอ", re.I), "link in bio"),
]
FILLER = {"#fyp", "#foryou", "#foryoupage", "#viral", "#trending", "#explore", "#explorepage", "#reels",
          "#tiktok", "#shorts", "#instagood", "#ฟีด", "#ขึ้นฟีด", "#อย่าปิดการมองเห็น", "#เทรนด์วันนี้", "#ไวรัล"}


def width(s):
    """visible characters: combining marks (category Mn) ride on the letter before them"""
    return sum(1 for ch in s if unicodedata.category(ch) != "Mn")


def window(text, cut):
    out, w = [], 0
    for ch in text:
        if unicodedata.category(ch) != "Mn":
            if w >= cut:
                break
            w += 1
        out.append(ch)
    return "".join(out)


def analyse(text, cut=CUT, keywords=()):
    s = text.strip()
    w = width(s)
    first = s.split("\n")[0].strip() if s else ""
    win = window(s, cut)
    tags = TAG_RE.findall(s)
    links = LINK_RE.findall(s)
    emoji = EMOJI_RE.findall(s)
    asks = [n for p, n in ASKS if p.search(s)]
    filler = [t for t in tags if t.lower() in FILLER]
    keywords = [k.strip() for k in keywords if k.strip()]
    checks = []
    add = lambda c, st, d: checks.append({"check": c, "status": st, "detail": d})

    add("LENGTH", "FAIL" if len(s) > LIMIT else "PASS", f"{len(s)} / {LIMIT} characters")
    if not first:
        add("FIRST LINE", "FAIL", "the first line is empty")
    elif first[0] in "#@" or EMOJI_RE.match(first):
        add("FIRST LINE", "FAIL", "starts with a hashtag, a mention or an emoji: open with a sentence")
    elif width(first) > cut:
        add("FIRST LINE", "WARN", f"{width(first)} characters, over {cut}: it gets cut. Fine if it cuts on the tension, not before the point")
    else:
        add("FIRST LINE", "PASS", f"{width(first)} characters, fully visible before 'more'")
    concrete = len(DIGIT_RE.findall(win)) + len(LATIN_NAME_RE.findall(win))
    add("CONCRETE", "PASS" if concrete else "WARN",
        "a number or a name is visible" if concrete else "no number or name in the visible part (add one if it fits)")
    if len(tags) > HASHTAG_LIMIT:
        add("HASHTAGS", "FAIL", f"{len(tags)} tags, over the limit of {HASHTAG_LIMIT}")
    elif filler:
        add("HASHTAGS", "WARN", f"{len(tags)} tags, some too general: {' '.join(filler[:4])}")
    else:
        add("HASHTAGS", "PASS", f"{len(tags)} tags" + (f": {' '.join(tags)}" if tags else ""))
    if tags and w > cut and any(t in win for t in tags):
        add("TAG PLACEMENT", "WARN", "a hashtag shows before 'more': move it to the end")
    add("LINKS", "WARN" if links else "PASS", "links in captions can't be tapped: use the bio or the first comment" if links else "no links")
    if len(asks) == 1:
        add("ONE ASK", "PASS", f"one ask: {asks[0]}")
    elif not asks:
        add("ONE ASK", "WARN", "no ask found: what should the viewer do?")
    else:
        add("ONE ASK", "WARN", f"{len(asks)} asks ({', '.join(asks)}): keep one")
    dens = len(emoji) * 100 / max(w, 1)
    add("EMOJI", "WARN" if dens > 4 else "PASS", f"{len(emoji)} emoji ({dens:.1f} per 100 characters)")
    if keywords:
        found = [k for k in keywords if k.lower() in s.lower()]
        missing = [k for k in keywords if k not in found]
        add("SEARCH TERMS", "PASS" if not missing else ("WARN" if found else "FAIL"),
            f"{len(found)}/{len(keywords)} search terms found" + (f" · missing: {', '.join(missing)}" if missing else ""))
    fails = sum(c["status"] == "FAIL" for c in checks)
    warns = sum(c["status"] == "WARN" for c in checks)
    return {"chars": len(s), "display": w, "cut": cut, "visible": win, "truncated": w > cut,
            "hashtags": tags, "asks": asks, "checks": checks,
            "verdict": "FIX" if fails else ("REVIEW" if warns else "READY")}


def render(a):
    print(f"\nCAPTION CHECK · {a['display']} characters · {len(a['hashtags'])} hashtags · {len(a['asks'])} asks")
    print("  What the feed shows:")
    for line in a["visible"].split("\n")[:6]:
        print(f"  | {line}")
    print("  | ... more" if a["truncated"] else "  | (the whole caption is visible)")
    for c in a["checks"]:
        print(f"  {c['status']:<5} {c['check']:<14} {c['detail']}")
    print(f"  VERDICT {a['verdict']}\n")


def main():
    ap = argparse.ArgumentParser(description="Check a short-clip caption.")
    ap.add_argument("input", nargs="?", default="-")
    ap.add_argument("--cut", type=int, default=CUT)
    ap.add_argument("--keywords", default="")
    ap.add_argument("--json", action="store_true")
    a_ = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stdin.reconfigure(encoding="utf-8")
    raw = sys.stdin.read() if a_.input == "-" else open(a_.input, encoding="utf-8").read()
    a = analyse(raw, a_.cut, a_.keywords.split(","))
    print(json.dumps(a, ensure_ascii=False, indent=2)) if a_.json else render(a)
    sys.exit(0 if a["verdict"] == "READY" else 1)


if __name__ == "__main__":
    main()
