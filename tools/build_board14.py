#!/usr/bin/env python3
"""Ep14 "Be different this Ramadan" scene board (storyboards/14-be-different-ramadan/index.html).

Reuses the Ep10 board's look and helpers (marker, handwriting, highlighter, sticky notes, torn-paper quotes,
drawn circles / crosses, Hadi poses). Times are estimated from word counts until the voiceover is in.
Dashed boxes are images for the user to generate (prompts listed in the board's IMAGES section).
"""
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "storyboards/10-backbiting/index.html"
OUT = ROOT / "storyboards/14-be-different-ramadan"
WPS = 2.75

# image placeholders: number -> prompt (style lock in the board text)
IMAGES = {
 1: "A calendar on a wall with February 2027 showing, one date circled in green, a small crescent drawn beside it",
 2: "An empty bedroom: prayer mat rolled up in the corner, a phone glowing on the bed, nobody there",
 3: "A huge golden door slightly open with warm light pouring out, clouds around it, no people",
 4: "A young man in a green hoodie and white kufi walking out of a dark alley toward bright morning light, seen from behind",
}

# [part, tag, vo, visual-builder JS, [(cue word, beat text)], camera, filler]
S = [
 ["THE PATTERN", "sc", "Ramadan twenty twenty-seven is around eight weeks away, and for a lot of us, it's going to go the same way it always does.",
  "IMG(1,110,120,1050,600)+HW('~8 weeks',1250,200,110,'#1FA34A',-3)+HW('Ramadan 2027',1250,340,80)+HW('(around 8 Feb · moon sighting)',1250,450,44,'#8A8F98')",
  [("Ramadan", "Image 1 (calendar) fades in, slow zoom-in."), ("eight", "\"~8 weeks\" writes on in green."), ("same", "\"Ramadan 2027\" + small date note.")],
  "Slow zoom-in on the circled date.", "The green circle on the calendar pulses."],
 ["THE PATTERN", "wb", "The first few days are strong. We pray every prayer, we read Quran, we stay off our phones.",
  "MK('day 1',160,120,110,'#1FA34A',-3)+HW('✓ every prayer',220,330,80,'#1FA34A')+HW('✓ Quran',220,450,80,'#1FA34A')+HW('✓ phone away',220,570,80,'#1FA34A')+H('read-book',1250,260,640)",
  [("first", "Marker \"day 1\" in green."), ("pray", "✓ every prayer."), ("Quran", "✓ Quran."), ("phones", "✓ phone away; Hadi reading.")],
  "Static.", "Ticks glow one after another."],
 ["THE PATTERN", "wb", "By the second week, it starts slipping.",
  "MK('week 2',160,120,110,'#E8A92E',-3)+HW('✓ every prayer',220,330,80,'#9AA0A6')+XX(200,330,90)+HW('✓ Quran',220,450,80,'#9AA0A6')+H('sit-phone',1250,300,600)",
  [("second", "Marker \"week 2\" in orange."), ("slipping", "First tick gets crossed out; Hadi back on his phone.")],
  "Static.", "Phone glow flickers on Hadi."],
 ["THE PATTERN", "sc", "And by Eid, we're back to exactly who we were before it started.",
  "IMG(2,110,120,1100,620)+KW('back to square one',1180,820,70,'#E31B1B',-2)",
  [("Eid", "Image 2 (empty room, mat rolled up) crossfades in."), ("back", "\"back to square one\" punches in, red.")],
  "Slow push-in.", "Phone screen on the bed keeps glowing."],
 ["THE PURPOSE", "wb", "But Ramadan was never meant to be thirty days of being a different person, and then going back.",
  "HW('30 days of being different',260,240,90)+AR('M700,420 C900,520 1100,520 1300,420','#151515',8)+HW('then going back?',1150,480,80,'#E31B1B')+XX(1500,600,140)",
  [("thirty", "\"30 days of being different\" writes on."), ("going", "Arrow → \"then going back?\" + red ✕.")],
  "Static.", "Arrow wiggles."],
 ["THE PURPOSE", "ev", "Allah tells us why we fast. He says, fasting has been decreed upon you, as it was decreed upon those before you, so that you may become righteous.",
  "TORN('\"Decreed upon you is fasting as it was decreed upon those before you <span style=\\'background:#FFE14D\\'>that you may become righteous</span>\"','Surah al-Baqarah 2:183',260,200,1400,58,'QURAN')",
  [("Allah", "Torn-paper QURAN note tears in."), ("decreed", "The ayah writes on with the voice."), ("righteous", "\"that you may become righteous\" gets a yellow highlight.")],
  "Very slow push-in. No SFX on the ayah.", "Paper sways gently."],
 ["THE PURPOSE", "wb", "So that you may become something. Ramadan is supposed to change you, and the change is supposed to stay.",
  "KW('become',300,220,190,'#151515',-2)+SCRIB(320,450,800,'#1FA34A')+HL('change that stays',320,580,100,'#B8F0C6')+H('point-up',1350,300,620)",
  [("become", "Big \"become\" punches in, green underline."), ("stay", "Green highlighter: \"change that stays\"; Hadi points up.")],
  "Punch-in on \"become\".", "Underline wiggles; Hadi bobs."],
 ["START BEFORE", "ev", "And that change doesn't start on the first night of Ramadan. Allah says, Allah will not change the condition of a people until they change what is in themselves.",
  "HW(\"it doesn't start on night 1\",160,90,70,'#151515')+TORN('\"Indeed, Allah will not change the condition of a people <span style=\\'color:#1E7B4F\\'>until they change what is in themselves</span>.\"','Surah ar-Ra\\'d 13:11',260,260,1400,58,'QURAN')",
  [("doesn't", "\"it doesn't start on night 1\" writes on."), ("Allah", "Torn-paper QURAN note."), ("themselves", "\"until they change what is in themselves\" turns green.")],
  "Very slow push-in. No SFX on the ayah.", "Paper sways."],
 ["START BEFORE", "wb", "The people who come out of Ramadan different are almost always the ones who started before it arrived. If you wait for the moon to be sighted, you'll spend the first week just trying to wake up for suhoor.",
  "HW('start before',200,180,110,'#1FA34A',-3)+AR('M700,260 C860,200 1000,200 1120,260','#1FA34A',8)+HW('come out different',1140,200,80,'#1FA34A')+HW('wait for the moon…',200,560,90,'#E31B1B')+H('sleep',1200,520,420)",
  [("started", "\"start before\" → \"come out different\" (green)."), ("wait", "\"wait for the moon…\" in red."), ("suhoor", "Hadi asleep, missing suhoor.")],
  "Static.", "Zzz floats over sleeping Hadi."],
 ["START NOW", "wb", "So start now. Not with everything, just with something.",
  "KW('START NOW.',260,300,200,'#1FA34A',-2)+HW('not everything, just something',300,620,80)",
  [("start", "Big green \"START NOW.\" punches in."), ("something", "\"not everything, just something\".")],
  "Punch-in.", "Letters jiggle slightly."],
 ["START NOW", "wb", "Think about the one sin you keep going back to, the one you know is holding you back. The music, the lying, the things you look at, the way you talk to your parents.",
  "MK('one thing to LEAVE',160,90,90,'#E31B1B',-2)+NOTE('🎧<br>music',160,300,-6,'#FFB3C7')+NOTE('🤥<br>lying',540,320,4,'#FFB3C7')+NOTE('👀<br>what you look at',920,300,-3,'#FFB3C7')+NOTE('🗣️<br>how you talk to parents',1300,320,5,'#FFB3C7',330,44)",
  [("sin", "Marker \"one thing to LEAVE\" (red)."), ("music", "Pink notes slap on: music,"), ("lying", "lying,"), ("look", "what you look at,"), ("parents", "how you talk to your parents.")],
  "Static.", "Notes flutter at the corners."],
 ["START NOW", "wb", "And think about one good habit you've always wanted. Praying on time, reading a page of Quran, a few minutes of dhikr after Fajr.",
  "MK('one thing to BUILD',160,90,90,'#1FA34A',-2)+NOTE('🕌<br>pray on time',300,320,-5,'#B8F0C6')+NOTE('📖<br>a page of Quran',760,300,3,'#B8F0C6')+NOTE('📿<br>dhikr after Fajr',1220,320,-4,'#B8F0C6')",
  [("habit", "Marker \"one thing to BUILD\" (green)."), ("Praying", "Green notes: pray on time,"), ("page", "a page of Quran,"), ("dhikr", "dhikr after Fajr.")],
  "Static.", "Notes flutter."],
 ["START NOW", "wb", "One thing to leave, one thing to build. Start them this week, so by the time Ramadan comes, they're already moving.",
  "HW('1 to leave',260,260,110,'#E31B1B',-3)+HW('1 to build',1060,260,110,'#1FA34A',-3)+HL('start THIS week',520,560,110,'#FFE14D')+H('run',1450,480,480)",
  [("leave", "\"1 to leave\" (red) + \"1 to build\" (green)."), ("week", "Yellow highlighter: \"start THIS week\"; Hadi runs in.")],
  "Static.", "Hadi's run cycle loops."],
 ["NOT JUST FOOD", "ev", "Because Ramadan isn't just about food. The Prophet, sallallahu alayhi wa sallam, said, whoever doesn't give up false speech and acting on it, Allah has no need for him to leave his food and drink.",
  "HW(\"not just about food\",160,90,80)+XX(760,80,110)+TORN('\"Whoever does not give up forged speech and evil actions, Allah is not in need of his leaving his food and drink.\"','Sahih al-Bukhari 1903',260,260,1400,56)",
  [("food", "\"not just about food\" + red ✕ beside it."), ("whoever", "Torn-paper hadith tears in and writes on.")],
  "Slow push-in.", "Paper sways."],
 ["NOT JUST FOOD", "wb", "You can be hungry all day and still miss the whole point. The fast is meant to reach your tongue, your eyes, your phone, and your heart.",
  "HW('hungry ≠ the point',200,140,90)+HW('👅 tongue',220,400,80)+HW('👀 eyes',720,400,80)+HW('📱 phone',1160,400,80)+HEART(820,640,1.6)+HW('heart',1060,700,90,'#E31B1B')",
  [("hungry", "\"hungry ≠ the point\"."), ("tongue", "tongue,"), ("eyes", "eyes,"), ("phone", "phone,"), ("heart", "a red heart pops in: heart.")],
  "Static.", "Heart beats gently."],
 ["THE CHANCE", "sc", "And this is the best chance you'll get all year. The Prophet said, when Ramadan comes, the gates of Paradise are opened, the gates of the Fire are closed, and the devils are chained.",
  "IMG(3,110,120,1000,600)+HW('gates of Paradise: open',1150,200,60,'#1FA34A')+HW('gates of the Fire: closed',1150,320,60,'#E31B1B')+HW('devils: chained',1150,440,60,'#151515')+REF('Sahih al-Bukhari 1899 · Sahih Muslim 1079',1150,960)",
  [("chance", "Image 3 (golden door, light pouring out), slow zoom-in."), ("Paradise", "\"gates of Paradise: open\" (green)."), ("Fire", "\"gates of the Fire: closed\" (red)."), ("devils", "\"devils: chained\"; reference fades in.")],
  "Slow zoom-in toward the light.", "Light rays pulse from the door."],
 ["THE CHANCE", "wb", "A lot of the excuses we usually have, Allah removes them for this one month. What's left is just you and your choices.",
  "HW('excuses',300,200,100,'#9AA0A6')+XX(330,170,200)+HW('just you',300,520,110,'#151515')+HW('+ your choices',300,660,90,'#1FA34A')+H('hadi-think',1300,300,620)",
  [("excuses", "Grey \"excuses\" gets crossed out."), ("you", "\"just you\" + \"your choices\"; Hadi thinking.")],
  "Static.", "Hadi bobs."],
 ["THE OFFER", "ev", "Look at what's being offered. The Prophet said, whoever fasts Ramadan with faith, hoping for the reward from Allah, all of his past sins will be forgiven. All of them.",
  "TORN('\"Whoever observes fasts during the month of Ramadan out of sincere faith, and hoping to attain Allah\\'s rewards, then <span style=\\'background:#B8F0C6\\'>all his past sins will be forgiven</span>.\"','Sahih al-Bukhari 38',260,160,1400,54)+KW('ALL of them.',700,800,110,'#1FA34A',-2)",
  [("offered", "Torn-paper hadith tears in."), ("forgiven", "\"all his past sins will be forgiven\" highlighted green."), ("them.", "\"ALL of them.\" punches in.")],
  "Slow push-in.", "Paper sways."],
 ["THE OFFER", "ev", "And he also warned about the person who reaches Ramadan, and it comes and goes, and he isn't forgiven. Imagine being given the whole month, and walking out of it the same.",
  "TORN('\"…may a man upon whom Ramadan enters and then passes, before he is forgiven, be humiliated.\"','Jami\\' at-Tirmidhi 3545 · hasan sahih',260,180,1400,56)+HW('the whole month… and still the same?',360,780,76,'#E31B1B')",
  [("warned", "Torn-paper hadith tears in."), ("Imagine", "\"the whole month… and still the same?\" in red.")],
  "Slow push-in.", "Paper sways."],
 ["NO DESPAIR", "wb", "If you're thinking, I've messed up too much, I'm not that kind of person, that's exactly who this month is for.",
  "SPEECH(160,180,1.3)+HW('\"I\\'ve messed up too much\"',480,220,76)+HW('\"I\\'m not that kind of person\"',480,330,64,'#8A8F98')+H('sad',1350,300,560)+HL('this month is for YOU',300,720,100,'#B8F0C6')",
  [("thinking", "Speech bubble + \"I've messed up too much\"; Hadi sad."), ("kind", "\"I'm not that kind of person\"."), ("exactly", "Green highlighter: \"this month is for YOU\".")],
  "Static.", "Speech-bubble dots blink."],
 ["NO DESPAIR", "ev", "Allah says, O My servants who have transgressed against themselves, do not despair of the mercy of Allah. Indeed, Allah forgives all sins.",
  "TORN('\"O My servants who have transgressed against themselves, do not despair of the mercy of Allah. Indeed, <span style=\\'color:#1E7B4F\\'>Allah forgives all sins</span>.\"','Surah az-Zumar 39:53',260,200,1400,58,'QURAN')+HEART(1620,120,1.1,'#1FA34A')",
  [("Allah", "Torn-paper QURAN note."), ("despair", "The ayah writes on."), ("forgives", "\"Allah forgives all sins\" turns green; green heart pops in.")],
  "Very slow push-in. No SFX on the ayah.", "Heart beats gently."],
 ["NO DESPAIR", "wb", "It doesn't matter what last Ramadan looked like, or what this year looked like. It matters what you do with the next one.",
  "HW('last Ramadan',220,240,90,'#9AA0A6')+HW('this year',220,380,90,'#9AA0A6')+SCRIB(200,300,500,'#9AA0A6')+SCRIB(200,440,380,'#9AA0A6')+KW('the next one.',800,560,150,'#1FA34A',-2)",
  [("last", "Grey \"last Ramadan\", \"this year\" get scribbled through."), ("next", "Big green \"the next one.\"")],
  "Punch-in on \"the next one\".", "Scribbles wiggle."],
 ["AFTER RAMADAN", "wb", "And when Ramadan ends, don't let it all go. The Prophet said the most beloved deed to Allah is the one that's done regularly, even if it's small.",
  "HW(\"after Eid, don't let go\",160,100,80)+TORN('\"The most beloved deed to Allah is the most regular and constant even if it were little.\"','Sahih al-Bukhari 6464',260,300,1400,58)",
  [("ends", "\"after Eid, don't let go\"."), ("beloved", "Torn-paper hadith tears in.")],
  "Slow push-in.", "Paper sways."],
 ["AFTER RAMADAN", "wb", "Keep the one habit you built. Keep away from the one sin you left. That's how you know Ramadan actually worked.",
  "NOTE('✓ keep the habit',300,260,-4,'#B8F0C6',380,54)+NOTE('✕ stay away from the sin',900,280,4,'#FFB3C7',380,50)+HL('that\\'s how you know it worked',360,760,90,'#FFE14D')+H('celebrate',1500,380,520)",
  [("habit", "Green note: keep the habit."), ("sin", "Pink note: stay away from the sin."), ("worked", "Yellow highlighter + Hadi celebrates.")],
  "Static.", "Notes flutter; Hadi bounces."],
 ["THE END", "sc", "So don't wait for Ramadan to change you. Start changing now, and let Ramadan finish the job. Make twenty twenty-seven the year you came out of Ramadan as a different person, and stayed that way.",
  "IMG(4,0,0,1920,1080)+cap('START CHANGING NOW')",
  [("wait", "Image 4 (walking into the light), slow push-in."), ("now", "Caption \"START CHANGING NOW\"."), ("twenty", "Caption becomes \"BE DIFFERENT THIS RAMADAN\"; hold, then fade to black.")],
  "Slow push-in following him.", "Morning light grows."],
]


def main():
    src = SRC.read_text(encoding="utf-8")
    head = src[:src.index("const M=")]
    tail = src[src.index("// ---------- render ----------"):]
    head = re.sub(r"<title>.*?</title>", "<title>Be Different Board</title>", head)
    head = re.sub(r"<h1>.*?</h1>", "<h1>Be Different This Ramadan · Scene Board</h1>", head)
    imgs = "".join(f"<b>Image {n}:</b> {p}.<br>" for n, p in IMAGES.items())
    sub = ("Same look as the backbiting video: marker and handwriting, highlighter swipes, sticky notes, torn-paper notes for every "
           "Quran and hadith quote, drawn circles and crosses, Hadi poses. No rectangle pills. Times are <b>estimated</b> until the voiceover is in. "
           "Every card has a purple <b>Filler</b> line.<br><span class=\"tag sc\">SCENE</span> your image + overlays &nbsp; "
           "<span class=\"tag wb\">WHITEBOARD</span> builds item by item &nbsp; <span class=\"tag ev\">EVIDENCE</span> torn-paper Quran / hadith note"
           "<br><br><b>IMAGES TO GENERATE (4)</b>: warm hand-drawn cartoon, clean bold outlines, soft colours, 16:9, no text, no logos; "
           "the young man is Hadi (green hoodie, white kufi with green dots), seen from behind; no other faces.<br>" + imgs)
    head = re.sub(r'<div class="sub">.*?</div>\n<div class="stats"', f'<div class="sub">{sub}</div>\n<div class="stats"', head, flags=re.S)
    extra = ("const IMG=(n,x,y,w,h)=>`<div class=\"ph\" data-k=\"photo\" style=\"left:${x}px;top:${y}px;width:${w}px;height:${h}px;"
             "background:url(img/${n}.png) center/cover,#F6F4EF\"><span style=\"background:rgba(255,255,255,.85);padding:6px 16px;border-radius:10px\">IMAGE ${n}</span></div>`;\n")
    t, rows = 0.0, []
    for pt, tag, vo, sc, beats, cam, fill in S:
        words = vo.split()
        dur = len(words) / WPS
        bt = []
        for cue, txt in beats:
            idx = next((i for i, w in enumerate(words) if w.lower().strip(",.'\"").startswith(cue.lower())), 0)
            bt.append([round(t + idx / WPS, 1), txt])
        rows.append(f"[{json.dumps(pt)},{json.dumps(tag)},{t:.1f},{t + dur:.1f},{json.dumps(vo)},\n {sc},\n {json.dumps(bt)},{json.dumps(cam)},{json.dumps(fill)}],")
        t += dur
    body = "const S=[\n" + "\n".join(rows) + "\n];\n"
    total = t
    tail = re.sub(r"Length <b>~[^<]*</b>", f"Length <b>~{int(total // 60)}:{int(total % 60):02d} (estimated)</b>", tail)
    tail = tail.replace("(208/beats)", f"({total:.0f}/beats)")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "img").mkdir(exist_ok=True)
    if not (OUT / "hadi").exists():
        shutil.copytree(ROOT / "storyboards/10-backbiting/hadi", OUT / "hadi")
    (OUT / "index.html").write_text(head + extra + body + tail, encoding="utf-8")
    print(f"{len(S)} scenes, ~{total:.0f}s")


if __name__ == "__main__":
    main()
