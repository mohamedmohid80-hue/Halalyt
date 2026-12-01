"""Assemble remotion/Ep10Full.tsx from the board helpers + remotion/ep6/{helpers6.js,scenes-body.js} + the ep4 engine.
    python3 tools/build_ep10.py
"""
from pathlib import Path
R = Path(__file__).resolve().parent.parent
head = (R / "remotion/ep4/header.tsx").read_text().replace("staticFile('ep4v/x')", "staticFile('ep10v/x')").replace('Ep04 "Delaying Salah": full video, built from storyboards/04-salah-v4', 'Ep10 "Backbiting": full video, built from storyboards/10-backbiting')
board = (R / "storyboards/10-backbiting/index.html").read_text()
helpers = board[board.index("let _id=0;"):board.index("const S=[")]
helpers = helpers.replace("url(img/", "url(${A}img/").replace("url(bg-", "url(${A}bg-").replace("url(photos/", "url(${A}photos/").replace('src="hadi/', 'src="${A}hadi/')
css = board[board.index("/* scene elements"):board.index("</style>")].replace("`", "\\`") + ".hlbox,.hlbox *{color:transparent!important;background:transparent!important;border-color:transparent!important;text-shadow:none!important}.hlbox{box-shadow:0 0 0 8px var(--hl),0 0 28px var(--hl)!important}"
eng = (R / "remotion/ep8/engine.js").read_text()
for a, b in [("EP04F_", "EP10F_"), ("Ep04Full", "Ep10Full"), ("u.includes('ep4v')", "u.includes('ep10v')"), ("ep4 assets", "ep6 assets"), ("staticFile(`ep4v/sfx/", "staticFile(`ep10v/sfx/"), ("staticFile(`ep4v/${f}`)", "staticFile(`ep10v/${f}`)")]:
    eng = eng.replace(a, b)
head = head.replace("import {loadFont as lAmiri} from '@remotion/google-fonts/Amiri';", "import {loadFont as lAmiri} from '@remotion/google-fonts/Amiri';\nimport {loadFont as lMarker} from '@remotion/google-fonts/PermanentMarker';\nimport {loadFont as lCaveat} from '@remotion/google-fonts/Caveat';\nlMarker('normal', {weights: ['400'], subsets: ['latin']});\nlCaveat('normal', {weights: ['600', '700'], subsets: ['latin']});")
out = head.replace("/*CSS*/", css) + helpers + (R / "remotion/ep10/scenes-body.js").read_text() + eng
(R / "remotion/Ep10Full.tsx").write_text(out)
print("wrote remotion/Ep10Full.tsx")
