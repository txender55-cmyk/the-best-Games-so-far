#!/usr/bin/env python3
"""Generate grounded, animated top-down PNG characters for Pixel Harbor.

Install: python -m pip install -r requirements-art.txt
Run:     python tools/generate_pixel_art.py
Output:  assets/png/npcs/npc-001.png ... npc-100.png, each 4 directions x 4 frames.

Uses Pillow to draw at native pixel resolution (no vector upscaling). Outputs a
manifest with frame coordinates and baseline/contact points for game engines.
"""
from __future__ import annotations
import json, math, random
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "png" / "npcs"
W, H, SCALE, COLS, ROWS = 48, 64, 4, 4, 4
SKINS = ["#f1c99f", "#e5ad83", "#cf8d69", "#b97658", "#925d4a", "#f0d7b4", "#d89b76", "#a76c56", "#e8bc93", "#815343"]
HAIRS = ["#28232b", "#4a3029", "#744735", "#a65c3e", "#c28b56", "#ded0b0", "#5c526b", "#342d46", "#785d45", "#b8494f", "#293f4b", "#dd9b50"]
CLOTHES = ["#bd514e", "#4c83bc", "#548b60", "#dc9f4d", "#8963a6", "#40898a", "#d5c18b", "#54708d", "#bc7155", "#77934e", "#a94869", "#7785ae", "#e2d9c4", "#455568", "#bf8eaa", "#3e6e62"]
PANTS = ["#35465c", "#58463d", "#455d4a", "#564f69", "#735341", "#3b5864", "#766e50", "#42444c", "#5e6170", "#69464c"]
ACCENTS = ["#f0cc68", "#8edbd2", "#e6e3d5", "#e28c61", "#c8d6ed", "#e6a8b1", "#a9cb69", "#d2b9ef"]
HAIR_STYLES = ["crop", "swept", "long", "bun", "cap", "hood", "braids", "widehat", "mohawk", "bandana"]
ROLES = ["traveler", "shopkeeper", "ranger", "builder", "artist", "cook", "scholar", "courier", "farmer", "mechanic", "musician", "medic", "fisher", "guard", "gardener", "pilot", "teacher", "inventor", "miner", "captain"]


def rgb(color: str):
    return tuple(bytes.fromhex(color.lstrip("#")))


def shade(color: str, amount: float):
    c=rgb(color); return tuple(max(0,min(255,int(v*amount))) for v in c)


def rect(d, box, fill, outline=None):
    d.rectangle(box, fill=fill, outline=outline)


def draw_person(index: int, direction: int, frame: int) -> Image.Image:
    rng=random.Random(9200+index*17)
    skin=SKINS[(index*7+index//9)%len(SKINS)]
    hair=HAIRS[(index*5+index//7)%len(HAIRS)]
    shirt=CLOTHES[(index*11+index//6)%len(CLOTHES)]
    pants=PANTS[(index*3+index//5)%len(PANTS)]
    accent=ACCENTS[(index*7+index//4)%len(ACCENTS)]
    style=HAIR_STYLES[(index*3+index//10)%len(HAIR_STYLES)]
    # Native 48x64 art, then integer scale only. y=58 is the consistent ground contact.
    im=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    cx=24; gait=[0,-2,0,2][frame]; arm=[-2,0,2,0][frame]
    # Tight soft-edged pixel shadow directly under boots: anchors the sprite to the floor.
    d.ellipse((12,54,36,61),fill=(22,34,41,95))
    d.ellipse((16,55,32,59),fill=(22,34,41,55))
    # Walk cycle: alternating legs/boots; every frame has a planted foot.
    leg_shift = gait if frame in (0,2) else -gait
    leg_dark=shade(pants,.70); shirt_dark=shade(shirt,.72); skin_dark=shade(skin,.78)
    if direction in (0,2):
        rect(d,(18,39+leg_shift,22,53),pants); rect(d,(26,39-leg_shift,30,53),pants)
        rect(d,(17,51+leg_shift,23,57),"#303b46"); rect(d,(25,51-leg_shift,31,57),"#303b46")
        rect(d,(19,42+leg_shift,21,49),leg_dark); rect(d,(27,42-leg_shift,29,49),leg_dark)
    else:
        rect(d,(18,39+leg_shift,23,53),pants); rect(d,(25,39-leg_shift,30,53),pants)
        rect(d,(17,51+leg_shift,24,57),"#303b46"); rect(d,(24,51-leg_shift,31,57),"#303b46")
    # Arms swing opposite the legs; hands visibly extend beyond the tunic.
    if direction in (0,2):
        rect(d,(13,27+arm,17,40),shirt_dark); rect(d,(31,27-arm,35,40),shirt_dark)
        rect(d,(13,38+arm,17,43+arm),skin); rect(d,(31,38-arm,35,43-arm),skin)
        rect(d,(14,30+arm,16,37+arm),shirt); rect(d,(32,30-arm,34,37-arm),shirt)
    else:
        rect(d,(13,28+arm,18,40),shirt_dark); rect(d,(30,28-arm,35,40),shirt_dark)
        rect(d,(13,38+arm,18,43+arm),skin); rect(d,(30,38-arm,35,43-arm),skin)
    # Tunic silhouette, shaped shoulder seam, shaded sides, and individual trim design.
    rect(d,(16,24,32,43),shirt,shade(shirt,.48))
    rect(d,(14,28,33,39),shirt)
    rect(d,(16,25,18,40),shirt_dark); rect(d,(30,25,32,40),shirt_dark)
    rect(d,(19,24,29,27),shade(shirt,1.18)); rect(d,(19,40,29,42),accent)
    # Per-NPC tailor details: collar, placket, asymmetrical pockets, buttons, belt, insignia.
    rect(d,(21,23,27,26),accent); rect(d,(23,27,24,36),shade(accent,.72))
    if index%3==0:
        rect(d,(26,30,29,34),shade(shirt,.60),shade(shirt,.45)); rect(d,(27,31,28,32),accent)
    elif index%3==1:
        rect(d,(18,29,21,33),accent); rect(d,(19,30,20,32),shade(accent,.72))
    else:
        rect(d,(20,37,28,38),shade(accent,.78)); rect(d,(21,38,27,39),accent)
    for by in (29,33,37): rect(d,(24,by,24,by),"#f3e5bf")
    # Neck and head proportions; head is visible from every camera-facing direction.
    rect(d,(21,18,27,26),skin); rect(d,(22,20,27,26),skin_dark)
    rect(d,(16,8,31,22),skin,shade(skin,.58)); rect(d,(18,9,29,20),skin)
    # Ear pixels establish silhouette and facing, avoiding floating head/body separation.
    rect(d,(14,13,16,17),skin_dark); rect(d,(31,13,33,17),skin)
    if direction==2:  # face south / toward camera
        rect(d,(19,14,21,16),"#29313a"); rect(d,(27,14,29,16),"#29313a")
        rect(d,(21,18,27,19),shade(skin,.68)); rect(d,(22,20,26,20),"#9f4d47")
    elif direction==0:  # north: hair/back of head, no misplaced eyes
        rect(d,(17,10,30,19),hair)
    elif direction==1:  # east-facing profile
        rect(d,(28,14,30,16),"#29313a"); rect(d,(27,18,30,19),shade(skin,.66))
    else:  # west-facing profile
        rect(d,(18,14,20,16),"#29313a"); rect(d,(17,18,20,19),shade(skin,.66))
    # Ten head silhouettes with independently placed highlights, readable at native size.
    if style=="crop":
        rect(d,(15,6,32,11),hair); rect(d,(17,5,28,7),shade(hair,1.22)); rect(d,(15,10,17,14),hair)
    elif style=="swept":
        rect(d,(15,6,31,11),hair); rect(d,(19,5,30,7),shade(hair,1.20)); rect(d,(26,8,33,10),hair)
    elif style=="long":
        rect(d,(15,7,32,11),hair); rect(d,(14,10,17,24),hair); rect(d,(30,10,33,24),hair); rect(d,(18,5,28,7),shade(hair,1.18))
    elif style=="bun":
        rect(d,(15,6,32,11),hair); d.ellipse((27,2,34,9),fill=hair); rect(d,(18,5,27,7),shade(hair,1.18))
    elif style=="cap":
        rect(d,(15,5,32,11),"#334d62"); rect(d,(13,9,34,12),accent); rect(d,(27,11,35,13),"#334d62")
    elif style=="hood":
        rect(d,(13,6,34,21),shade(shirt,.60)); rect(d,(16,8,31,13),shirt); rect(d,(18,8,29,10),shade(shirt,1.2))
    elif style=="braids":
        rect(d,(15,6,32,11),hair); rect(d,(14,12,17,23),hair); rect(d,(30,12,33,23),hair)
        rect(d,(13,21,17,24),accent); rect(d,(30,21,34,24),accent); rect(d,(18,5,27,7),shade(hair,1.2))
    elif style=="widehat":
        rect(d,(17,6,30,10),"#805b3b"); rect(d,(12,8,35,11),accent); rect(d,(18,5,28,6),"#b58a54")
    elif style=="mohawk":
        rect(d,(16,8,31,11),hair); rect(d,(21,3,26,11),accent); rect(d,(22,4,24,9),shade(accent,1.12))
    else:  # bandana
        rect(d,(15,6,32,11),hair); rect(d,(15,9,32,12),"#b9494c"); rect(d,(30,11,35,16),"#b9494c"); rect(d,(18,5,28,7),shade(hair,1.18))
    # Profession badges, tools, shoulder packs, and scarves add a distinctive read.
    role=ROLES[index%len(ROLES)]
    if role in ("courier","ranger","traveler","pilot"):
        rect(d,(32,27,37,40),shade(accent,.82),shade(accent,.55)); rect(d,(33,29,36,31),accent)
        rect(d,(33,35,36,37),shade(accent,.68))
    if role in ("builder","mechanic","miner","inventor"):
        rect(d,(15,37,19,45),"#7c573c"); rect(d,(13,35,21,37),"#c4c7bb"); rect(d,(15,34,18,35),"#e8d8a5")
    if role in ("shopkeeper","cook","farmer","gardener"):
        rect(d,(17,34,31,41),shade(accent,.90)); rect(d,(19,36,29,38),accent)
    if index%7==0:
        rect(d,(29,27,32,30),"#f3cb62"); rect(d,(30,28,31,29),"#fff5cf")
    # Pixel-perfect scaling makes the image directly usable in a nearest-filtered game.
    return im.resize((W*SCALE,H*SCALE),Image.Resampling.NEAREST)


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    entries=[]
    dirs=["south","west","east","north"]
    for n in range(100):
        sheet=Image.new("RGBA",(W*SCALE*COLS,H*SCALE*ROWS),(0,0,0,0))
        for row,direction in enumerate((2,3,1,0)):
            for frame in range(4):
                sheet.alpha_composite(draw_person(n,direction,frame),(frame*W*SCALE,row*H*SCALE))
        name=f"npc-{n+1:03d}.png"; sheet.save(OUT/name,optimize=True)
        entries.append({"id":f"npc-{n+1:03d}","file":name,"role":ROLES[n%len(ROLES)],"sheetWidth":W*SCALE*COLS,"sheetHeight":H*SCALE*ROWS,"frameWidth":W*SCALE,"frameHeight":H*SCALE,"directions":dirs,"framesPerDirection":4,"rows":"south, west, east, north","groundContact":{"x":24*SCALE,"y":58*SCALE},"origin":"top-left","filter":"nearest"})
    manifest={"name":"Pixel Harbor Grounded NPC Animation Pack","canvas":"native 48x64 pixels, exported at 4x nearest-neighbor","sheet":"each NPC is its own 768x1024 transparent PNG; columns are frames, rows are directions","fps":8,"directions":dirs,"framesPerDirection":4,"baselineY":58,"shadow":"painted beneath the boots in each frame","characters":entries}
    (OUT/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
    print(f"Generated 100 grounded 4-direction walk sheets in {OUT}")

if __name__=="__main__": main()
