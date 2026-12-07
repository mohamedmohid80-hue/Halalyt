#!/usr/bin/env python3
"""Build the Ep12 scene board (storyboards/12-making-money/index.html).

47 shots in video order. Times are estimated from word counts until the
voiceover is in; they snap to real word timings when the video is built.
"""
from pathlib import Path
from PIL import Image
import html

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "storyboards/12-making-money"
SRC = ROOT / "images/ep12"
WPS = 2.75  # words per second (approx. ElevenLabs pace)

# helpers producing overlay HTML in 1920x1080 space
def cap(t, y=40, c="#fff", size=70):
    sh = "0 3px 14px rgba(0,0,0,.85),0 0 4px #000" if c == "#fff" else "0 0 12px #fff,0 0 4px #fff"
    return f'<div class="cap" style="top:{y}px;color:{c};font-size:{size}px;text-shadow:{sh}">{t}</div>'

def hw(t, x, y, size=90, c="#151515", rot=-2):
    return f'<div class="hw" style="left:{x}px;top:{y}px;font-size:{size}px;color:{c};transform:rotate({rot}deg)">{t}</div>'

def hl(t, x, y, size=90, col="#FFE14D", rot=-2):
    return (f'<div class="hw" style="left:{x}px;top:{y}px;font-size:{size}px;transform:rotate({rot}deg);'
            f'background:linear-gradient(transparent 40%,{col} 40%,{col} 88%,transparent 88%);padding:0 16px">{t}</div>')

def xx(x, y, s=220):
    return (f'<svg class="a" style="left:{x}px;top:{y}px" width="{s}" height="{s}"><path d="M14,14 L{s-14},{s-14} '
            f'M{s-14},14 L14,{s-14}" stroke="#E31B1B" stroke-width="22" stroke-linecap="round"/></svg>')

def ref(t):
    return f'<div class="ref">{t}</div>'

def quote(t, src, y=780):
    return (f'<div class="qt" style="top:{y}px">{t}<div class="qs">{src}</div></div>')

def circ(cx, cy, rx, ry):
    return (f'<svg class="a" style="left:{cx-rx-20}px;top:{cy-ry-20}px;overflow:visible" width="{2*rx+40}" height="{2*ry+40}">'
            f'<path d="M{rx+20+rx*.1},20 C{2*rx+40},10 {2*rx+50},{2*ry+30} {rx+20},{2*ry+25} C-5,{2*ry+20} -5,15 {rx+20+rx*.25},25" '
            f'fill="none" stroke="#E31B1B" stroke-width="10" stroke-linecap="round"/></svg>')

# (image, part, voiceover, overlay, motion, filler)
F, W = "FULL", "WHITEBOARD"
S = [
 ("F1", "INTRO", "How did Muslims make money fourteen hundred years ago?",
  cap("HOW DID MUSLIMS MAKE MONEY<br>1400 YEARS AGO?", 50), "Slow zoom-in 100→108%.", "Market crowd drifts with the zoom; caption types on."),
 ("W1", "INTRO", "There were no offices,", None,
  "Pops in, gentle scale 100→104%.", "Red ✕ slashes over the desk."),
 ("W2", "INTRO", "no salaries,", None,
  "Pops in.", "Red ✕ over the cash machine."),
 ("W3", "INTRO", "no online businesses.", None,
  "Pops in, slight wobble.", "Laptop shakes; ✕ draws."),
 ("F2", "INTRO", "But the Prophet, sallallahu alayhi wa sallam, and his companions all worked, and most of them worked with their hands.",
  hl("they worked with their hands", 520, 900, 80), "Slow push-in toward the weaver.", "Sparks flicker on the anvil (light glow)."),
 ("F3", "THE PROPHET ﷺ", "Let's start with the Prophet himself. Before he became a prophet, he was a shepherd.",
  cap("A SHEPHERD", 50), "Slow pan right across the hills.", "Sun rays pulse softly."),
 ("W4", "THE PROPHET ﷺ", "He said, Allah didn't send any prophet except that he shepherded sheep. The companions asked, you too? And he said, yes,",
  None, "Pops in.", "Sheep bob gently, out of step."),
 ("W5", "THE PROPHET ﷺ", "I used to look after the sheep of the people of Makkah for a few qirats.",
  None, "Coins drop in one by one.", "Coins clink and settle."),
 ("F4", "THE PROPHET ﷺ", "Later on, he became a trader. He took Khadijah's goods with the caravans up to Syria,",
  cap("A TRADER", 50), "Slow pan left to right along the caravan.", "Heat shimmer on the horizon."),
 ("W6", "THE PROPHET ﷺ", "and he was so honest that people called him al-Amin, the trustworthy one.",
  None, "Pops in.", "Handshake sparkle pulses."),
 ("W7", "THE PROPHET ﷺ", "And Khadijah herself was one of the most successful businesswomen in Makkah.",
  None, "Pops in, slow drift.", "Scale pans tilt gently back and forth."),
 ("F5", "MAKKAH", "Trade was the heart of Makkah.",
  cap("MAKKAH", 50), "Slow zoom-in toward the Kaaba.", "Traders in the foreground drift with the zoom."),
 ("F6", "MAKKAH", "Allah even mentions it in the Quran, the caravans of winter and summer.",
  cap("“THE CARAVAN OF WINTER AND SUMMER”", 900, size=64) + ref("Surah Quraysh 106:2"), "Slow push-in on the split line.", "Snow flakes drift on the left, sun glow pulses on the right."),
 ("W8", "MAKKAH", "In winter, the Quraysh traveled south to Yemen, and in summer, north to Syria,",
  None,
  "Camel slides along the dotted line.", "Dotted line draws on ahead of the camel."),
 ("F7", "MAKKAH", "buying and selling everything from spices to cloth to leather.",
  hw("spices", 1000, 820, 80, "#fff") + hw("cloth", 140, 300, 80, "#fff") + hw("leather", 160, 60, 80, "#fff"),
  "Slow push-in on the scale.", "Words pop in one by one as they're said."),
 ("F8", "MADINAH", "When the Muslims moved to Madinah, things looked different.",
  cap("MADINAH", 50), "Slow zoom-in following the camels.", "Palm fronds sway."),
 ("F9", "MADINAH", "The Ansar, the people of Madinah, were farmers.",
  cap("THE ANSAR · FARMERS", 50), "Slow pan up toward the climber.", "Water in the channel glints."),
 ("W9", "MADINAH", "Their wealth was in their date palms and their land.",
  None, "Pops in.", "Fronds sway, dates bounce."),
 ("F10", "MADINAH", "The Muhajirun, who came from Makkah, were traders, and they spent their days in the market.",
  cap("THE MUHAJIRUN · TRADERS", 50) + ref("Sahih al-Bukhari 2047"), "Slow push-in on the coin hand-over.", "Coin glints."),
 ("W10", "ABDUR RAHMAN IBN AWF", "There's one story that shows this perfectly. When Abdur Rahman ibn Awf arrived in Madinah, he had nothing.",
  None, "Pops in.", "Empty pockets flap."),
 ("W11", "ABDUR RAHMAN IBN AWF", "The Prophet made him a brother with Sad ibn ar-Rabi, one of the richest men of the Ansar, and Sad offered him half of everything he owned.",
  None, "Bag slides from left man toward right man.", "Sparkle over the bag."),
 ("W12", "ABDUR RAHMAN IBN AWF", "Abdur Rahman said, may Allah bless you in your family and your wealth. Just show me the market.",
  None, "Pops in, slight punch-in on the pointing hand.", "Lantern flickers."),
 ("W13", "ABDUR RAHMAN IBN AWF", "And he didn't come back that day until he'd made a profit on some dried yogurt and butter.",
  None, "Pops in.", "Sparkle over the pot."),
 ("W14", "ABDUR RAHMAN IBN AWF", "Years later, he was one of the richest companions.",
  None, "Slow pan along the camel line.", "Camels bob in step."),
 ("F11", "ABU BAKR", "Abu Bakr was a merchant too.",
  cap("A MERCHANT TOO", 50), "Slow push-in on the cloth stall.", "Cloth rolls bob on the shoulder."),
 ("W15", "ABU BAKR", "When he became the khalifah, he said, my people know my work was always enough to provide for my family, but now I'll be busy with the affairs of the Muslims.",
  None, "Pops in.", "Scrolls settle one by one."),
 ("F12", "OTHER WORK", "Others did whatever work they could find. Khabbab ibn al-Aratt was a blacksmith.",
  cap("A BLACKSMITH", 50) + ref("Sahih al-Bukhari 2091"), "Slow push-in on the anvil.", "Sparks fly and flicker."),
 ("F13", "OTHER WORK", "Before Ali married Fatimah, he arranged to collect a grass called idhkhir",
  hw("idhkhir", 1200, 760, 100, "#fff"), "Slow pan right toward the camel.", "Grass sways."),
 ("W16", "OTHER WORK", "and sell it to the goldsmiths,", None,
  "Pops in.", "Gold glints."),
 ("W17", "OTHER WORK", "to pay for his wedding feast.", None,
  "Pops in.", "Gentle steam lines over the plate."),
 ("F14", "OTHER WORK", "And women worked too. Zaynab bint Jahsh, one of the Prophet's wives, worked with her hands",
  cap("WOMEN WORKED TOO", 50), "Slow push-in on the loom.", "Lantern flickers."),
 ("W18", "OTHER WORK", "and gave what she earned in charity.", None,
  "Coins fall from hand to hand.", "Coins keep dropping in a loop."),
 ("W19", "NO SHAME", "And the Prophet made it clear there's no shame in any of this. He said, nobody has ever eaten better food than what he earned with his own hands.",
  None, "Pops in.", "Chewing bob; sparkle over the bread."),
 ("F15", "NO SHAME", "And he said it's better for you to take a rope, collect a bundle of firewood, carry it on your back and sell it,",
  ref("Sahih al-Bukhari 1471"), "Slow push-in following him down the path.", "Dust drifts at his feet."),
 ("W20", "NO SHAME", "than to ask people for money.", None,
  "Man walks right; bowl stays.", "✕ over the empty bowl."),
 ("W21", "HOW YOU EARN", "But it wasn't just about making money. It was about how you made it. Allah says, Allah has permitted trade and forbidden interest.",
  None, "Pops in. No SFX on the ayah.", "Scale pans sway slightly."),
 ("W22", "HOW YOU EARN", "So no riba, no loans with interest.", None,
  "Stacks grow one by one, then ✕.", "Sparkle over tallest stack."),
 ("F16", "HONESTY", "And honesty was everything. One day the Prophet walked past a pile of food in the market, pushed his hand into it, and his fingers came out wet.",
  circ(820, 680, 300, 110), "Slow push-in on the basket.", "Sweat drop on the seller twitches."),
 ("W23", "HONESTY", "The seller said, it got rained on.", None,
  "Pops in.", "Rain drops loop."),
 ("W24", "HONESTY", "The Prophet said, then why didn't you put the wet part on top, so people could see it? Whoever cheats is not one of us.",
  None, "Pops in, slow push-in.", "He glances side to side."),
 ("F17", "HONESTY", "He also said, if the buyer and the seller are honest and clear about what they're selling, their deal is blessed.",
  cap("HONEST = BLESSED", 50) + ref("Sahih al-Bukhari 2079"), "Slow push-in on the handshake.", "Warm light pulses."),
 ("W25", "HONESTY", "And if they lie and hide things, the blessing is wiped out.",
  None, "Coins fall out of the hole.", "Coins keep spilling."),
 ("F18", "FRIDAY", "Work also had its place. On Friday, Allah says, when the prayer is over,",
  cap("JUMUAH", 50), "Slow pan following the men to the market.", "People drift with the pan."),
 ("W26", "FRIDAY", "spread out in the land and seek the bounty of Allah. So they'd stop for Jumuah, and then go straight back to work.",
  None, "Figures slide apart. No SFX on the ayah.", "Walking bob."),
 ("F19", "ENDING", "So fourteen hundred years ago, Muslims were shepherds, traders, farmers, blacksmiths and craftsmen.",
  "", "Slow push-in along the dotted path.", "Path dots draw on as each job is named."),
 ("F20", "ENDING", "Some became rich, and some had very little.",
  hw("rich", 420, 900, 110, "#fff") + hw("very little", 1300, 900, 110, "#fff"), "Static split, slow push-in.", "Each side brightens as it's said."),
 ("F21", "ENDING", "But they all worked, they stayed honest, and they never let money come before Allah.",
  cap("THEY NEVER LET MONEY<br>COME BEFORE ALLAH", 50), "Slow zoom-out, then fade to black.", "Sun glow pulses; lanterns flicker."),
]

# Whiteboard frames: the drawing is shown at 80% at the top of the cream board,
# so the words sit underneath it instead of on top of it.
# (icons drawn in the drawing's own 1920x1080 space, text under the drawing)
def under(t, c="#151515", mark=None, size=96):
    bg = (f"background:linear-gradient(transparent 40%,{mark} 40%,{mark} 88%,transparent 88%);padding:0 18px;"
          if mark else "")
    return f'<div class="under"><span style="color:{c};font-size:{size}px;{bg}">{t}</span></div>'

def qunder(t, src):
    return f'<div class="qunder">{t}<div class="qs">{src}</div></div>'

# drawings that run off the edge of the frame are shown full size, words in their empty corner
FULLW = {"W8", "W18"}

WOV = {
 "W1": (xx(1500, 120), under("no offices", "#E31B1B")),
 "W2": (xx(1500, 120), under("no salaries", "#E31B1B")),
 "W3": (xx(1300, 100), under("no online businesses", "#E31B1B")),
 "W4": ("", qunder("“Allah did not send any prophet except that he shepherded sheep.”", "Sahih al-Bukhari 2262")),
 "W5": ("", under("a few qirats") + ref("Sahih al-Bukhari 2262")),
 "W6": ("", under("al-Amin, the trustworthy one", mark="#FFE14D")),
 "W7": ("", under("a successful businesswoman")),
 "W8": (hw("Yemen", 120, 820, 120, "#2F80ED", 0) + hw("Syria", 1560, 470, 120, "#E8590C", 0) + ref("Tafsir Ibn Kathir"), ""),
 "W9": ("", under("date palms", "#1FA34A")),
 "W10": ("", under("Abdur Rahman ibn Awf had <u>nothing</u>")),
 "W11": ("", under("half of everything")),
 "W12": ("", under("“just show me the market”", mark="#FFE14D") + ref("Sahih al-Bukhari 2049")),
 "W13": ("", under("+ profit", "#1FA34A")),
 "W14": ("", under("one of the richest companions")),
 "W15": ("", qunder("“…now I will be busy with the affairs of the Muslims.”", "Sahih al-Bukhari 2070")),
 "W16": ("", under("sold to the goldsmiths", "#C98A0B")),
 "W17": ("", under("his wedding feast") + ref("Sahih al-Bukhari 2089")),
 "W18": (hw("charity", 220, 820, 120, "#1FA34A", -3) + ref("Sahih Muslim 2452"), ""),
 "W19": ("", qunder("“No one has eaten better food than what he earned with his own hands.”", "Sahih al-Bukhari 2072")),
 "W20": (xx(280, 560, 220), under("work &gt; asking", mark="#FFE14D")),
 "W21": ("", qunder("“Allah has permitted trade and has forbidden interest.”", "Surah al-Baqarah 2:275")),
 "W22": (xx(1300, 120, 300), under("no riba", "#E31B1B")),
 "W23": ("", under("“it got rained on”")),
 "W24": ("", under("“Whoever cheats is not one of us”", mark="#FFB3C7") + ref("Sahih Muslim 102")),
 "W25": ("", under("the blessing is wiped out", "#E31B1B")),
 "W26": ("", qunder("“…disperse within the land and seek from the bounty of Allah”", "Surah al-Jumu'ah 62:10")),
}


BG = {}


def main():
    img_dir = OUT / "img"
    img_dir.mkdir(parents=True, exist_ok=True)
    for p in SRC.glob("*.png"):
        im = Image.open(p).convert("RGB")
        im.thumbnail((1280, 720))
        im.save(img_dir / (p.stem + ".jpg"), quality=82)
        # board colour = the drawing's own paper colour, so no edge shows
        w, h = im.size
        px = sorted(im.getpixel((x, y)) for x in range(0, w, 16) for y in (3, h - 4))
        BG[p.stem] = "#%02x%02x%02x" % px[len(px) // 2]

    t = 0.0
    out = ['<div class="grid">']
    for i, (img, pt, vo, ov, mv, fill) in enumerate(S, 1):
        dur = max(1.6, len(vo.split()) / WPS)
        kind = F if img.startswith("F") else W
        f = lambda x: f"{int(x // 60)}:{int(x % 60):02d}"
        out.append(
            f'<div class="panel"><div class="frame"><div class="scene" style="background:{BG[img] if kind == W else '#111'}">'
            + (f'<img class="bgimg" src="img/{img}.jpg">{ov}' if kind == F else
             f'<div class="wimg{" full" if img in FULLW else ""}"><img class="bgimg" src="img/{img}.jpg">{WOV[img][0]}</div>{WOV[img][1]}')
            + '</div></div>'
            f'<div class="meta"><div class="t">#{i} · ~{f(t)} · {dur:.1f}s '
            f'<span class="tag {"f" if kind == F else "w"}">{kind}</span> <span class="file">{img}</span><span class="pt">{pt}</span></div>'
            f'<div class="vo">“{html.escape(vo)}”</div>'
            f'<div class="row"><b>Move</b> {mv}</div><div class="row fl"><b>Filler</b> {fill}</div></div></div>')
        t += dur
    out.append("</div>")
    total = t
    head = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Making Money Board</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@700;900&family=Nunito:wght@700;800;900&family=Comic+Neue:ital,wght@1,700&family=Caveat:wght@700&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#EDEAE4;font-family:Nunito,sans-serif;color:#151515;padding:28px;width:2050px}}
h1{{font:900 38px Poppins;margin-bottom:6px}}
.sub{{font:700 16px Nunito;margin-bottom:8px;max-width:1990px;line-height:1.45}}
.stats{{font:900 17px Nunito;margin:4px 0 14px;display:flex;gap:26px}}.stats b{{color:#C0392B}}
.part{{font:900 24px Poppins;margin:24px 0 12px;color:#333}}
.grid{{display:grid;grid-template-columns:repeat(3,650px);gap:20px}}
.panel{{background:#fff;border-radius:12px;overflow:hidden;box-shadow:0 3px 12px rgba(0,0,0,.08)}}
.frame{{width:650px;height:366px;position:relative;overflow:hidden;border-bottom:1px solid #eee}}
.scene{{width:1920px;height:1080px;transform:scale(.33854);transform-origin:0 0;position:absolute;top:0;left:0;overflow:hidden;background:#111}}
.scene.wbg{{background:#FCF9EE}}
.bgimg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.a{{position:absolute}}
.cap{{position:absolute;left:0;right:0;text-align:center;font:italic 700 70px 'Comic Neue';text-transform:uppercase;line-height:1.15}}
.hw{{position:absolute;font:700 90px Caveat;white-space:nowrap;line-height:1.1}}
.ref{{position:absolute;right:30px;bottom:26px;background:rgba(0,0,0,.62);color:#fff;font:800 34px Nunito;padding:6px 20px;border-radius:12px}}
.qt{{position:absolute;left:160px;right:160px;text-align:center;font:italic 700 56px 'Comic Neue';color:#151515;line-height:1.2}}
.qs{{font:800 32px Nunito;color:#777;font-style:normal;margin-top:8px}}
.meta{{padding:10px 14px 14px;font-size:14px;line-height:1.38}}
.t{{font:900 17px Poppins;color:#C0392B}}
.tag{{display:inline-block;font:900 11px Nunito;border-radius:6px;padding:2px 7px;margin-left:6px;vertical-align:middle;color:#fff}}
.tag.f{{background:#E8590C}}.tag.w{{background:#2F80ED}}
.file{{font:900 13px Nunito;color:#888;margin-left:4px}}
.vo{{font-weight:800;margin:4px 0 8px;font-size:13.5px;font-style:italic;color:#333}}
.row{{font-size:12.5px;opacity:.85;margin-top:3px}}.row b{{font-size:11px;text-transform:uppercase;margin-right:6px}}
.fl b{{color:#8E44AD}}
.pt{{float:right;font:900 11px Nunito;color:#999;letter-spacing:.5px;margin-top:5px}}
.wimg{{position:absolute;left:192px;top:10px;width:1920px;height:1080px;transform:scale(.8);transform-origin:0 0}}
.wimg.full{{left:0;top:0;transform:none}}
.under{{position:absolute;left:0;right:0;top:880px;text-align:center;font:700 96px Caveat;line-height:1.1}}
.qunder{{position:absolute;left:120px;right:120px;top:875px;text-align:center;font:italic 700 50px 'Comic Neue';color:#151515;line-height:1.15}}
.qunder .qs{{font-size:28px;margin-top:4px}}
</style></head><body>
<h1>How Muslims Made Money 1400 Years Ago · Scene Board</h1>
<div class="sub">All 47 of your images in video order, one per shot: <b>21 full scenes</b> (slow zoom or pan) and <b>26 whiteboard frames</b> (pop in on the cream board), joined with soft crossfades, the same style as the "day in the life" video. Overlays are kept light: a short Comic Neue caption on some full scenes, a word or two of handwriting on the whiteboards, red crosses for things that didn't exist, quotes written under the drawing, and the reference in a small corner tag. No rectangle word boxes. Times are <b>estimated</b> until the voiceover is in, then they snap to your real words.</div>
<div class="stats"><span>Length <b>~{int(total // 60)}:{int(total % 60):02d} (estimated)</b></span><span>Shots <b>{len(S)}</b></span><span>Average <b>one new image every {total / len(S):.1f} s</b>, plus overlay beats in between</span></div>
"""
    (OUT / "index.html").write_text(head + "".join(out) + "</body></html>", encoding="utf-8")
    print(f"{len(S)} shots, ~{total:.0f}s")


if __name__ == "__main__":
    main()
