#!/usr/bin/env python3
"""Ep12 "How Muslims made money 1400 years ago": shot list + overlay cues timed to the voiceover.

Writes remotion/ep12-shots.json and copies the images, voiceover and sfx into public/ep12v/.
Each shot starts on its first spoken words; each overlay appears on the word it cues.
Images are named by the file labels the user generated (F1-F21, W1-W26).
"""
import json
import re
import shutil
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
WORDS = json.load(open(ROOT / "audio/12-making-money.words.json"))
PUB = ROOT / "public/ep12v"

norm = lambda w: re.sub(r"[^a-z0-9']", "", w.lower())
WN = [norm(w[0]) for w in WORDS]


def find(phrase, after=0.0):
    """Start time of the first occurrence of `phrase` (whisper spelling) at or after `after`."""
    p = [norm(x) for x in phrase.split()]
    for i in range(len(WN) - len(p) + 1):
        if WORDS[i][1] >= after - 0.01 and WN[i:i + len(p)] == p:
            return WORDS[i][1]
    raise SystemExit(f"cue not found after {after:.2f}: {phrase!r}")


# overlay builders (all positions in 1920x1080 space)
def cap(t): return {"k": "cap", "t": t}                       # top caption (full scenes); a later cap replaces it
def capb(t): return {"k": "capb", "t": t}                     # bottom caption (full scenes)
def hw(t, x, y, size=100, c="#151515", rot=-2, img=False):    # handwriting; img=True: drawn inside the whiteboard drawing
    return {"k": "hw", "t": t, "x": x, "y": y, "size": size, "c": c, "rot": rot, "img": img}
def under(t, c="#151515", mark=None):                         # handwriting under the drawing; a later one replaces it
    return {"k": "under", "t": t, "c": c, "mark": mark}
def quote(t, src): return {"k": "quote", "t": t, "src": src}  # quote under the drawing; replaces `under`
def ref(t): return {"k": "ref", "t": t}
def xx(x, y, s=220, img=True): return {"k": "xx", "x": x, "y": y, "s": s, "img": img}
def circ(cx, cy, rx, ry): return {"k": "circ", "cx": cx, "cy": cy, "rx": rx, "ry": ry}

WHITE = "#fff"
B2070 = "Sahih al-Bukhari 2070"

# (image, first words of the shot, camera move, [(cue words | seconds after shot start, overlay), ...])
# move: zin (slow zoom-in), zout, panR, panL, panU, pop (whiteboard)
SHOTS = [
 ("F1", "how did muslims", "zin", [(0.3, cap("HOW DID MUSLIMS MAKE MONEY<br>1400 YEARS AGO?"))]),
 ("W1", "there were no offices", "pop", [("offices", xx(1500, 120)), ("no offices", under("no offices", "#E31B1B"))]),
 ("W2", "no salaries", "pop", [("salaries", xx(1500, 120)), ("salaries", under("no salaries", "#E31B1B"))]),
 ("W3", "no online", "pop", [("online", xx(1300, 100)), ("online", under("no online businesses", "#E31B1B"))]),
 ("F2", "but the prophet", "zin", [("all worked", cap("THEY ALL WORKED")), ("with their hands", capb("WITH THEIR HANDS"))]),
 ("F3", "let's start with", "panR", [("before he became", cap("BEFORE PROPHETHOOD")), ("shepherd", cap("A SHEPHERD"))]),
 ("W4", "he said allah", "pop", [("allah didn't", quote("“Allah did not send any prophet except that he shepherded sheep.”", "Sahih al-Bukhari 2262")),
                                 ("you too", hw("you too?", 180, 120, 110, img=True)), ("yes", hw("yes!", 1450, 80, 120, "#1FA34A", img=True))]),
 ("W5", "i used to", "pop", [("sheep of the people", under("the sheep of Makkah")), ("qirats", under("for a few qirats")), (1.0, ref("Sahih al-Bukhari 2262"))]),
 ("F4", "later on he", "panR", [("trader", cap("A TRADER")), ("syria", hw("→ Syria", 1380, 260, 120, WHITE, 0))]),
 ("W6", "and he was so", "pop", [("honest", under("so honest…")), ("amin", under("al-Amin, the trustworthy one", mark="#FFE14D"))]),
 ("W7", "and khadija herself", "pop", [("khadija", under("Khadijah")), ("successful", under("a successful businesswoman"))]),
 ("F5", "trade was the heart", "zin", [(0.3, cap("MAKKAH"))]),
 ("F6", "allah even mentions", "zin", [("quran", ref("Surah Quraysh 106:2")), ("caravans", capb("“THE CARAVAN OF WINTER AND SUMMER”"))]),
 ("W8", "in winter the", "full", [("yemen", hw("Yemen", 120, 820, 130, "#2F80ED", 0, True)), ("syria", hw("Syria", 1560, 470, 130, "#E8590C", 0, True)),
                                  (1.0, ref("Tafsir Ibn Kathir"))]),
 ("F7", "buying and selling", "zin", [("spices", hw("spices", 1000, 820, 100, WHITE)), ("cloth", hw("cloth", 140, 300, 100, WHITE)),
                                      ("leather", hw("leather", 160, 60, 100, WHITE))]),
 ("F8", "when the muslims moved", "zin", [("medina", cap("MADINAH"))]),
 ("F9", "the ansar the", "panU", [("ansar", cap("THE ANSAR")), ("farmers", cap("THE ANSAR · FARMERS"))]),
 ("W9", "their wealth was", "pop", [("date palms", under("date palms", "#1FA34A")), ("land", under("date palms & land", "#1FA34A"))]),
 ("F10", "the muhajirun who", "zin", [("muhajirun", cap("THE MUHAJIRUN")), ("traders", cap("THE MUHAJIRUN · TRADERS")),
                                      ("market", ref("Sahih al-Bukhari 2047"))]),
 ("W10", "there's one story", "pop", [("story", under("one story…")), ("abdur rahman ibn", under("Abdur Rahman ibn Awf")),
                                      ("nothing", under("Abdur Rahman ibn Awf had <u>nothing</u>"))]),
 ("W11", "the prophet made him", "pop", [("brother", under("made brothers")), ("richest", under("one of the richest of the Ansar")),
                                         ("half", under("half of everything"))]),
 ("W12", "abdur rahman said", "pop", [("may allah", under("“may Allah bless you”")), ("just show", under("“just show me the market”", mark="#FFE14D")),
                                      ("market", ref("Sahih al-Bukhari 2049"))]),
 ("W13", "and he didn't come", "pop", [("didn't come back", under("same day…")), ("profit", under("+ profit", "#1FA34A")),
                                       ("yogurt", under("+ profit on yogurt & butter", "#1FA34A"))]),
 ("W14", "years later he", "pop", [("richest", under("one of the richest companions"))]),
 ("F11", "abu bakr was", "zin", [("merchant", cap("ABU BAKR · A MERCHANT"))]),
 ("W15", "when he became", "pop", [("khalifa", under("when he became khalifah")),
                                   ("my people", quote("“My people know that my profession was not incapable of providing substance to my family.”", B2070)),
                                   ("but now", quote("“…I will be busy serving the Muslim nation.”", B2070))]),
 ("F12", "others did whatever", "zin", [("whatever work", cap("WHATEVER WORK THEY COULD FIND")), ("blacksmith", cap("A BLACKSMITH")),
                                        ("blacksmith", ref("Sahih al-Bukhari 2091"))]),
 ("F13", "before ali married", "panR", [("ali", cap("BEFORE ALI'S WEDDING")), ("ithir", hw("idhkhir", 1200, 760, 110, WHITE))]),
 ("W16", "and sell it to", "pop", [("goldsmiths", under("sold to the goldsmiths", "#C98A0B"))]),
 ("W17", "to pay for his", "pop", [("wedding", under("his wedding feast")), (0.6, ref("Sahih al-Bukhari 2089"))]),
 ("F14", "and women worked", "zin", [("women", cap("WOMEN WORKED TOO")), ("her hands", capb("WITH THEIR HANDS"))]),
 ("W18", "and gave what", "full", [("charity", hw("charity", 220, 820, 130, "#1FA34A", -3, True)), (0.6, ref("Sahih Muslim 2452"))]),
 ("W19", "and the prophet made it clear", "pop", [("shame", under("no shame in any of this")),
                                                  ("nobody", quote("“Nobody has ever eaten a better meal than that which one has earned by working with one's own hands.”", "Sahih al-Bukhari 2072"))]),
 ("F15", "and he said it's better", "zin", [("rope", hw("a rope", 1250, 110, 100, WHITE)), ("firewood", hw("firewood", 1300, 230, 100, WHITE)),
                                            ("sell it", hw("sell it", 1350, 350, 100, WHITE)), ("sell it", ref("Sahih al-Bukhari 1471"))]),
 ("W20", "than to ask", "pop", [("ask", xx(280, 560, 220)), ("money", under("work &gt; asking", mark="#FFE14D"))]),
 ("W21", "but it wasn't just", "pop", [("how you made", under("how you made it")),
                                       ("allah has permitted", quote("“Allah has permitted trade and has forbidden interest.”", "Surah al-Baqarah 2:275"))]),
 ("W22", "so no riba", "pop", [("riba", xx(1300, 120, 300)), ("riba", under("no riba", "#E31B1B")), ("loans", under("no riba · no interest", "#E31B1B"))]),
 ("F16", "and honesty was", "zin", [("honesty", cap("HONESTY WAS EVERYTHING")), ("pushed his hand", circ(820, 680, 300, 110)),
                                    ("wet", hw("wet!", 1180, 520, 120, WHITE, -6))]),
 ("W23", "the seller said", "pop", [("rained", under("“it got rained on”"))]),
 ("W24", "the prophet said then", "pop", [("wet part", under("put the wet part on top")),
                                          ("whoever", under("“He who deceives is not of me”", mark="#FFB3C7")), ("whoever", ref("Sahih Muslim 102"))]),
 ("F17", "he also said", "zin", [("honest", cap("HONEST & CLEAR")), ("blessed", cap("HONEST & CLEAR = BLESSED")), ("blessed", ref("Sahih al-Bukhari 2079"))]),
 ("W25", "and if they lie", "pop", [("lie", under("lie & hide", "#E31B1B")), ("wiped", under("the blessing is wiped out", "#E31B1B"))]),
 ("F18", "work also had", "panR", [("friday", cap("FRIDAY")), ("prayer is over", cap("AFTER JUMUAH"))]),
 ("W26", "spread out in", "pop", [(0.1, quote("“…disperse within the land and seek from the bounty of Allah”", "Surah al-Jumu'ah 62:10")),
                                  ("stop for", under("Jumuah → straight back to work"))]),
 ("F19", "so 1400 years ago", "zin", [("shepherds", hw("shepherds", 230, 40, 90, WHITE, 0)), ("traders", hw("traders", 860, 60, 90, WHITE, 0)),
                                      ("farmers", hw("farmers", 1420, 560, 90, WHITE, 0)), ("blacksmiths", hw("blacksmiths", 120, 600, 90, WHITE, 0)),
                                      ("craftsmen", hw("craftsmen", 1160, 760, 90, WHITE, 0))]),
 ("F20", "some became rich", "zin", [("rich", hw("rich", 420, 900, 120, WHITE)), ("very little", hw("very little", 1300, 900, 120, WHITE))]),
 ("F21", "but they all worked", "zout", [("worked", cap("THEY ALL WORKED")), ("stayed honest", cap("THEY STAYED HONEST")),
                                         ("money come", cap("THEY NEVER LET MONEY<br>COME BEFORE ALLAH"))]),
]


def main():
    PUB.mkdir(parents=True, exist_ok=True)
    (PUB / "sfx").mkdir(exist_ok=True)
    shutil.copy(ROOT / "audio/12-making-money.mp3", PUB / "vo.mp3")
    shutil.copy(ROOT / "public/ep10v/sfx/thud.wav", PUB / "sfx/thud.wav")
    out, last = [], 0.0
    for img, first, move, items in SHOTS:
        t0 = 0.0 if img == "F1" else max(last, find(first, last) - 0.12)
        im = Image.open(ROOT / f"images/ep12/{img}.png").convert("RGB")
        w, h = im.size
        px = sorted(im.getpixel((x, y)) for x in range(0, w, 16) for y in (3, h - 4))
        bg = "#%02x%02x%02x" % px[len(px) // 2]
        im.resize((1920, 1080), Image.LANCZOS).save(PUB / f"{img}.jpg", quality=90)
        its = []
        for cue, it in items:
            at = t0 + cue if isinstance(cue, (int, float)) else find(cue, t0)
            its.append({**it, "at": round(at, 2)})
        out.append({"img": img, "t": round(t0, 2), "move": move, "bg": bg, "items": its})
        last = t0 + 0.5
    end = round(WORDS[-1][2] + 1.2, 2)
    json.dump({"end": end, "shots": out}, open(ROOT / "remotion/ep12-shots.json", "w"), indent=1, ensure_ascii=False)
    for a, b in zip(out, out[1:] + [{"t": end, "img": "END"}]):
        print(f'{a["img"]:>4} {a["t"]:7.2f}  {b["t"] - a["t"]:5.2f}s  beats {len(a["items"])}')
    print("end", end)


if __name__ == "__main__":
    main()
