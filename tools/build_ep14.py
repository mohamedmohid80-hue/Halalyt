#!/usr/bin/env python3
"""Ep14 "Be different this Ramadan": full video, built from storyboards/14-be-different-ramadan (same layouts),
timed to audio/14-be-different-ramadan.words.json.
    python3 tools/build_ep14.py   -> remotion/Ep14Full.tsx + public/ep14v/
Scene items: (cue, anim, js, opts). cue = phrase (time of its first word, searched forward from the
scene start) or '+0.8' (seconds after the previous item).
"""
import json, re, shutil
from pathlib import Path

R = Path(__file__).resolve().parent.parent
W = json.load(open(R / "audio/14-be-different-ramadan.words.json"))
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
NW = [norm(w[0]) for w in W]


def find(phrase, after):
    toks = [norm(t) for t in phrase.split() if norm(t)]
    for i in range(len(W)):
        if W[i][1] < after - 0.05:
            continue
        # allow whisper to glue/split tokens: compare concatenations
        cat, j = "", i
        while j < len(W) and len(cat) < len("".join(toks)):
            cat += NW[j]; j += 1
        if cat == "".join(toks):
            return W[i][1]
    near = " ".join(w[0] for w in W if after - 2 < w[1] < after + 12)
    raise SystemExit(f"cue not found: {phrase!r} after {after:.2f}\n  near: {near}")


G, RD, GR, BK = "'#1FA34A'", "'#E31B1B'", "'#9AA0A6'", "'#151515'"
q = "{sfx:0}"
PIC = "PIC"  # PIC(n,x,y,w,h) photo-style image (defined in the body)

# torn-paper quote: blank card + lines that write on with the voice
def quote(src, y, lines, tag="", x=260, w=1400, size=54, lh=74, cue0=None):
    h = lh * len(lines) + (45 if tag else 10)
    items = [(cue0 or lines[0][0], "rise", f"TORN(SP({h}),{json.dumps(src)},{x},{y},{w},{size},'{tag}')", q)]
    for k, (cue, txt, col) in enumerate(lines):
        items.append((cue, "fade", f"TL({json.dumps(txt)},{y + (95 if tag else 60) + k * lh},{size},'{col}',{x + 70},{w - 140})", q))
    return items

B, GRN = "#1b1b1b", "#1E7B4F"

SCN = [
 # 1 · calendar
 ("ramadan 2027", .04, [
  ("ramadan 2027", "fade", "PIC(1,110,130,1050,590)", "{idle:'zoom'}"),
  ("8 weeks", "wipe", f"CIRC(640,415,40,38,{G})", "{d:.5,idle:'pulse'}"),
  ("8 weeks", "wipe", f"HW('~8 weeks',1250,200,120,{G},-3)", "{d:.6}"),
  ("lot of us", "wipe", "HW('Ramadan 2027',1250,350,84)", "{d:.6}"),
  ("same way", "fade", "HW('(around 8 Feb · moon sighting)',1250,465,44,'#8A8F98')", q),
 ]),
 # 2 · day 1
 ("the first few", 0, [
  ("the first few", "wipe", f"MK('day 1',160,120,110,{G},-3)", "{d:.5}"),
  ("strong", "slideR", "H('read-book',1250,260,640)", "{sfx:0,idle:'bob'}"),
  ("pray every", "wipe", f"HW('✓ every prayer',220,330,80,{G})", "{d:.5}"),
  ("read quran", "wipe", f"HW('✓ Quran',220,450,80,{G})", "{d:.4}"),
  ("stay off", "wipe", f"HW('✓ phone away',220,570,80,{G})", "{d:.5}"),
 ]),
 # 3 · week 2
 ("by the second", 0, [
  ("by the second", "wipe", "MK('week 2',160,120,110,'#E8A92E',-3)", "{d:.5}"),
  ("by the second", "fade", f"HW('✓ every prayer',220,330,80,{GR})", q),
  ("by the second", "fade", f"HW('✓ Quran',220,450,80,{GR})", q),
  ("week", "slideR", "H('sit-phone',1250,300,600)", "{sfx:0,idle:'bob'}"),
  ("slipping", "stamp", "XX(200,330,90)", "{}"),
  ("+0.4", "stamp", "XX(200,450,90)", q),
 ]),
 # 4 · empty room
 ("and by eid", .05, [
  ("and by eid", "fade", "PIC(2,110,120,1100,620)", "{idle:'zoom'}"),
  ("exactly", "stamp", f"KW('back to square one',1150,800,70,{RD},-2)", q),
 ]),
 # 5 · purpose
 ("but ramadan was", 0, [
  ("but ramadan was", "wipe", "MK('the point?',160,90,90,'#151515',-2)", "{d:.5}"),
  ("30 days", "wipe", "HW('30 days of being different',220,280,90)", "{d:.8}"),
  ("being a different", "wipe", "AR('M700,460 C900,560 1100,560 1300,460','#151515',8)", "{}"),
  ("then going", "wipe", f"HW('then going back?',1150,520,80,{RD})", "{d:.5}"),
  ("+0.3", "stamp", "XX(1600,640,140)", "{idle:'pulse'}"),
 ]),
 # 6 · 2:183
 ("allah tells us", .03, [
  ("allah tells us", "wipe", "HW('why do we fast?',160,90,76)", "{d:.6}"),
  *quote("Surah al-Baqarah 2:183", 240, [
     ("fasting has been", '"Decreed upon you is fasting', B),
     ("as it was decreed", 'as it was decreed upon those before you,', B),
     ("so that you", 'that you may become righteous."', GRN)], tag="QURAN"),
 ]),
 # 7 · become
 ("so that you may become something", 0, [
  ("so that you may become something", "stamp", f"KW('become',300,200,200,{BK},-2)", "{}"),
  ("+0.5", "wipe", f"SCRIB(320,450,780,{G})", "{d:.5,idle:'pulse'}"),
  ("change you", "slideR", "H('point-up',1350,300,620)", "{sfx:0,idle:'bob'}"),
  ("change is supposed", "wipe", "HL('change that stays',320,600,100,'#B8F0C6')", "{d:.6}"),
 ]),
 # 8 · 13:11
 ("and that change", .03, [
  ("and that change", "wipe", "HW(\"it doesn't start on night 1\",160,90,70)", "{d:.7}"),
  *quote("Surah ar-Ra'd 13:11", 260, [
     ("allah will not", '"Indeed, Allah will not change', B),
     ("condition", 'the condition of a people', B),
     ("until they", 'until they change what is in themselves."', GRN)], tag="QURAN", cue0="allah says"),
 ]),
 # 9 · start before
 ("the people who", 0, [
  ("the people who", "wipe", "HW('come out different',1140,200,80,'#1FA34A')", "{d:.6}"),
  ("started before", "wipe", f"HW('start before',200,180,110,{G},-3)", "{d:.5}"),
  ("arrived", "wipe", f"AR('M700,270 C860,210 1000,210 1110,260',{G},8)", "{}"),
  ("if you wait", "wipe", f"HW('wait for the moon…',200,560,90,{RD})", "{d:.6}"),
  ("first week", "slideR", "H('sleep',1200,520,420)", "{sfx:0,idle:'bob'}"),
  ("sahur", "pop", "HW('missed suhoor',1080,470,60,'#8A8F98',-4)", q),
 ]),
 # 10 · start now
 ("so start now", 0, [
  ("so start now", "stamp", f"KW('START NOW.',260,280,200,{G},-2)", "{idle:'pulse'}"),
  ("not with", "wipe", "HW('not everything,',300,620,84)", "{d:.5}"),
  ("just with", "wipe", f"HW('just something',820,620,84,{G})", "{d:.5}"),
 ]),
 # 11 · leave
 ("think about the one", 0, [
  ("think about the one", "wipe", f"MK('one thing to LEAVE',160,90,90,{RD},-2)", "{d:.6}"),
  ("holding you", "slideR", "H('hadi-think',1660,620,420)", "{sfx:0,idle:'bob'}"),
  ("the music", "pop", "NOTE('🎧<br>music',160,300,-6,'#FFB3C7')", q),
  ("the lying", "pop", "NOTE('🤥<br>lying',540,320,4,'#FFB3C7')", q),
  ("look at", "pop", "NOTE('👀<br>what you look at',920,300,-3,'#FFB3C7')", q),
  ("talk to your", "pop", "NOTE('🗣️<br>how you talk to parents',1300,320,5,'#FFB3C7',330,44)", q),
 ]),
 # 12 · build
 ("and think about one", 0, [
  ("and think about one", "wipe", f"MK('one thing to BUILD',160,90,90,{G},-2)", "{d:.6}"),
  ("praying on", "pop", "NOTE('🕌<br>pray on time',300,320,-5,'#B8F0C6')", q),
  ("reading a page", "pop", "NOTE('📖<br>a page of Quran',760,300,3,'#B8F0C6')", q),
  ("few minutes", "pop", "NOTE('📿<br>dhikr after Fajr',1220,320,-4,'#B8F0C6')", q),
 ]),
 # 13 · this week
 ("one thing to leave", 0, [
  ("one thing to leave", "wipe", f"HW('1 to leave',260,240,110,{RD},-3)", "{d:.5}"),
  ("one thing to build", "wipe", f"HW('1 to build',900,240,110,{G},-3)", "{d:.5}"),
  ("start them", "wipe", "HL('start THIS week',260,520,110,'#FFE14D')", "{d:.6}"),
  ("by the time", "slideR", "H('run',1450,460,500)", "{sfx:0,idle:'bob'}"),
  ("already moving", "wipe", f"HW('already moving →',300,760,80,{G})", "{d:.6}"),
 ]),
 # 14 · not just food
 ("because ramadan", .03, [
  ("because ramadan", "wipe", "HW('not just about food',160,90,80)", "{d:.6}"),
  ("food", "stamp", "XX(780,90,100)", "{}"),
  *quote("Sahih al-Bukhari 1903", 260, [
     ("whoever doesn't", '"Whoever does not give up forged speech', B),
     ("allah has no", 'and evil actions, Allah is not in need', B),
     ("leave his food", 'of his leaving his food and drink."', B)], cue0="the prophet"),
 ]),
 # 15 · tongue eyes phone heart
 ("you can be hungry", 0, [
  ("you can be hungry", "wipe", "HW('hungry all day',200,140,90)", "{d:.6}"),
  ("miss the whole", "wipe", f"HW('≠ the point',760,140,90,{RD})", "{d:.5}"),
  ("tongue", "pop", "HW('👅 tongue',220,400,80)", q),
  ("your eyes", "pop", "HW('👀 eyes',720,400,80)", q),
  ("your phone", "pop", "HW('📱 phone',1160,400,80)", q),
  ("heart", "pop", "HEART(820,620,1.6)", "{sfx:0,idle:'pulse'}"),
  ("heart", "wipe", f"HW('heart',1060,680,90,{RD})", "{d:.4}"),
 ]),
 # 16 · gates
 ("and this is the best", .05, [
  ("and this is the best", "fade", "PIC(3,90,150,960,540)", "{idle:'zoom'}"),
  ("best chance", "wipe", "HW('the best chance all year',110,720,64)", "{d:.7}"),
  ("paradise", "wipe", f"HW('gates of Paradise: open',1150,200,60,{G})", "{d:.6}"),
  ("the fire", "wipe", f"HW('gates of the Fire: closed',1150,320,60,{RD})", "{d:.6}"),
  ("devils", "wipe", "HW('devils: chained',1150,440,60,'#151515')", "{d:.5}"),
  ("devils", "fade", "REF('Sahih al-Bukhari 1899 · Sahih Muslim 1079',1150,960)", q),
 ]),
 # 17 · excuses
 ("a lot of the excuses", 0, [
  ("a lot of the excuses", "wipe", f"HW('excuses',300,200,100,{GR})", "{d:.5}"),
  ("allah removes", "stamp", "XX(330,170,200)", "{}"),
  ("one month", "slideR", "H('hadi-think',1300,300,620)", "{sfx:0,idle:'bob'}"),
  ("just you", "wipe", "HW('just you',300,500,110,'#151515')", "{d:.5}"),
  ("your choices", "wipe", f"HW('+ your choices',300,650,90,{G})", "{d:.6}"),
 ]),
 # 18 · bukhari 38
 ("look at what's", .03, [
  ("look at what's", "wipe", "HW(\"look what's on offer\",160,80,70)", "{d:.6}"),
  *quote("Sahih al-Bukhari 38", 190, [
     ("whoever fasts", '"Whoever observes fasts during Ramadan', B),
     ("with faith", "out of sincere faith, and hoping to attain", B),
     ("hoping for", "Allah's rewards, then all his past sins", GRN),
     ("past sins", 'will be forgiven."', GRN)], size=52, lh=70, cue0="the prophet said"),
  ("all of them", "stamp", f"KW('ALL of them.',700,830,110,{G},-2)", "{idle:'pulse'}"),
 ]),
 # 19 · tirmidhi warning
 ("and he also", .03, [
  *quote("Jami' at-Tirmidhi 3545 · hasan sahih", 160, [
     ("warned", '"…may a man upon whom Ramadan', B),
     ("reaches ramadan", 'enters and then passes, before he', B),
     ("isn't forgiven", 'is forgiven, be humiliated."', RD.strip("'"))], cue0="and he also"),
  ("imagine", "wipe", f"HW('the whole month…',360,720,76,{RD})", "{d:.6}"),
  ("walking out", "wipe", f"HW('and still the same?',860,800,76,{RD})", "{d:.6}"),
 ]),
 # 20 · messed up
 ("if you're thinking", 0, [
  ("if you're thinking", "pop", "SPEECH(160,180,1.3)", "{sfx:0,idle:'pulse'}"),
  ("messed up", "wipe", "HW('\"I\\'ve messed up too much\"',480,220,76)", "{d:.7}"),
  ("messed up", "slideR", "H('sad',1350,300,560)", "{sfx:0,idle:'bob'}"),
  ("not that kind", "wipe", "HW('\"I\\'m not that kind of person\"',480,330,64,'#8A8F98')", "{d:.7}"),
  ("exactly who", "wipe", "HL('this month is for YOU',300,700,100,'#B8F0C6')", "{d:.7}"),
 ]),
 # 21 · 39:53
 ("allah says o", .03, [
  *quote("Surah az-Zumar 39:53", 220, [
     ("o my servants", '"O My servants who have transgressed', B),
     ("against themselves", 'against themselves, do not despair', B),
     ("mercy of", 'of the mercy of Allah. Indeed,', B),
     ("allah forgives", 'Allah forgives all sins."', GRN)], tag="QURAN", cue0="allah says o"),
  ("forgives all", "pop", f"HEART(1620,110,1.1,{G})", "{sfx:0,idle:'pulse'}"),
 ]),
 # 22 · the next one
 ("it doesn't matter", 0, [
  ("last ramadan", "wipe", f"HW('last Ramadan',220,220,90,{GR})", "{d:.5}"),
  ("this year", "wipe", f"HW('this year',220,360,90,{GR})", "{d:.4}"),
  ("it matters", "wipe", f"SCRIB(200,280,520,{GR})", "{d:.4}"),
  ("+0.3", "wipe", f"SCRIB(200,420,380,{GR})", "{d:.4}"),
  ("next one", "stamp", f"KW('the next one.',760,560,150,{G},-2)", "{idle:'pulse'}"),
 ]),
 # 23 · 6464
 ("and when ramadan ends", .03, [
  ("and when ramadan ends", "wipe", "HW(\"after Eid, don't let go\",160,100,80)", "{d:.7}"),
  *quote("Sahih al-Bukhari 6464", 300, [
     ("most beloved", '"The most beloved deed to Allah', B),
     ("done regularly", 'is the most regular and constant', GRN),
     ("even if", 'even if it were little."', B)], cue0="the prophet said"),
 ]),
 # 24 · keep it
 ("keep the one", 0, [
  ("keep the one", "pop", "NOTE('✓ keep the habit',300,240,-4,'#B8F0C6',380,54)", q),
  ("keep away", "pop", "NOTE('✕ stay away from the sin',860,260,4,'#FFB3C7',380,50)", q),
  ("that's how", "wipe", "HL(\"that's how you know it worked\",300,740,90,'#FFE14D')", "{d:.8}"),
  ("actually worked", "slideR", "H('celebrate',1500,360,540)", "{sfx:0,idle:'bob'}"),
 ]),
 # 25 · end
 ("so don't wait", .08, [
  ("so don't wait", "fade", "PIC(4,0,0,1920,1080,1)", "{}"),
  ("start changing", "pop", "END('START CHANGING NOW')", "{out:0}"),
  ("make 2027", "pop", "END('BE DIFFERENT THIS RAMADAN')", q),
 ]),
]


def main():
    scenes, starts = [], []
    t = 0.0
    for start, *_ in SCN:
        t = find(start, t)
        starts.append(t)
    end = W[-1][2]
    body = [
        "// ---------- ep14 scenes: times are the real voiceover word timings (audio/14-be-different-ramadan.words.json) ----------",
        "const I=(at,a,h,o={})=>({at,a,h,...o});",
        "const q={sfx:0};",
        "const TL=(t,y,size=54,c='#1b1b1b',x=330,w=1260)=>`<div class=\"lbl\" data-k=\"text\" data-over=\"1\" style=\"left:${x}px;top:${y}px;width:${w}px;text-align:center;font:italic 700 ${size}px 'Comic Neue';color:${c};line-height:1.3;white-space:normal\">${t}</div>`;",
        "const SP=h=>`<div style=\"height:${h}px\"></div>`;",
        "const PIC=(n,x,y,w,h,full=0)=>`<div class=\"photo\" data-k=\"photo\" style=\"left:${x}px;top:${y}px;width:${w}px;height:${h}px;background-image:url(${A}img/${n}.png);${full?'border:0;border-radius:0;box-shadow:none':''}\"></div>`;",
        "const END=t=>`<div class=\"lbl\" data-k=\"text\" style=\"left:0;width:1920px;top:860px;text-align:center;font:italic 700 96px 'Comic Neue';color:#fff;text-transform:uppercase;text-shadow:0 4px 18px rgba(0,0,0,.85),0 0 4px #000\">${t}</div>`;",
        "const SC=[",
    ]
    for k, (start, zoom, items) in enumerate(SCN):
        fr = 0 if k == 0 else round(starts[k] - 0.15, 2)
        to = round(starts[k + 1] - 0.15, 2) if k + 1 < len(SCN) else round(end + 0.8, 2)
        body.append(f"// {k + 1}")
        body.append(f"{{from:{fr},to:{to},zoom:{zoom},items:[")
        prev = starts[k]
        outs = []
        for cue, anim, js, opts in items:
            if cue.startswith("+"):
                at = prev + float(cue[1:])
            else:
                at = find(cue, starts[k])
            at = max(at, fr + 0.05)
            prev = at
            outs.append([at, anim, js, opts])
        # an item with {out:0} disappears when the next item appears
        for i, o in enumerate(outs):
            if "out:0" in o[3]:
                o[3] = o[3].replace("out:0", f"out:{outs[i + 1][0] - 0.1:.2f}")
        for at, anim, js, opts in outs:
            body.append(f" I({at:.2f},'{anim}',{js},{opts}),")
        body.append("]},")
    body.append("];")
    body.append(f"const TMAP=[[0,0],[1000,1000]];const VO_PARTS=[['vo.mp3',0]];const VO_TOTAL={end:.2f};")
    (R / "remotion/ep14").mkdir(exist_ok=True)
    (R / "remotion/ep14/scenes-body.js").write_text("\n".join(body) + "\n")

    head = (R / "remotion/ep4/header.tsx").read_text().replace("staticFile('ep4v/x')", "staticFile('ep14v/x')").replace(
        'Ep04 "Delaying Salah": full video, built from storyboards/04-salah-v4', 'Ep14 "Be different this Ramadan": full video, built from storyboards/14-be-different-ramadan')
    board = (R / "storyboards/14-be-different-ramadan/index.html").read_text()
    helpers = board[board.index("let _id=0;"):board.index("const S=[")]
    helpers = helpers.replace('src="hadi/', 'src="${A}hadi/').replace('background:#FFFDF6', 'background:#F6EEDB')
    css = board[board.index("/* scene elements"):board.index("</style>")].replace("`", "\\`")
    eng = (R / "remotion/ep8/engine.js").read_text()
    for a, b in [("EP04F_", "EP14F_"), ("Ep04Full", "Ep14Full"), ("u.includes('ep4v')", "u.includes('ep14v')"), ("staticFile(`ep4v/sfx/", "staticFile(`ep14v/sfx/"), ("staticFile(`ep4v/${f}`)", "staticFile(`ep14v/${f}`)")]:
        eng = eng.replace(a, b)
    head = head.replace("import {loadFont as lAmiri} from '@remotion/google-fonts/Amiri';", "import {loadFont as lAmiri} from '@remotion/google-fonts/Amiri';\nimport {loadFont as lMarker} from '@remotion/google-fonts/PermanentMarker';\nimport {loadFont as lCaveat} from '@remotion/google-fonts/Caveat';\nlMarker('normal', {weights: ['400'], subsets: ['latin']});\nlCaveat('normal', {weights: ['600', '700'], subsets: ['latin']});")
    out = head.replace("/*CSS*/", css) + helpers + (R / "remotion/ep14/scenes-body.js").read_text() + eng
    (R / "remotion/Ep14Full.tsx").write_text(out)

    P = R / "public/ep14v"
    (P / "img").mkdir(parents=True, exist_ok=True)
    (P / "sfx").mkdir(exist_ok=True)
    for n in range(1, 5):
        shutil.copy(R / f"storyboards/14-be-different-ramadan/img/{n}.png", P / f"img/{n}.png")
    shutil.copy(R / "audio/14-be-different-ramadan.mp3", P / "vo.mp3")
    shutil.copy(R / "public/ep10v/sfx/thud.wav", P / "sfx/thud.wav")
    if (P / "hadi").exists():
        shutil.rmtree(P / "hadi")
    shutil.copytree(R / "storyboards/14-be-different-ramadan/hadi", P / "hadi")
    print(f"wrote remotion/Ep14Full.tsx · {len(SCN)} scenes · {end:.1f}s")
    for k, s in enumerate(starts):
        print(f"  {k + 1:2d} {s:6.2f}  {SCN[k][0]}")


main()
