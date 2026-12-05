#!/usr/bin/env python3
"""Render a varied, original procedural audio pack to 16-bit WAV using only Python's stdlib.

Usage: python tools/generate_game_audio.py [--out assets/audio/generated] [--variations 4]
This is a sound-design starting point: deterministic seeds, multi-layer envelopes,
filtered noise, pitch movement, and short early reflections help prevent copy-paste feel.
"""
from __future__ import annotations
import argparse, math, random, struct, wave
from pathlib import Path

RATE = 22050
# cue: (family, duration seconds, base pitch, end pitch, noise mix, attack, decay)
CUES = {
    # Footsteps vary with surface, weight, and cadence.
    "step_grass": ("step", .30, 125, 68, .68, .004, .20),
    "step_gravel": ("step", .34, 210, 82, .82, .002, .24),
    "step_wood": ("step", .29, 155, 74, .55, .003, .21),
    "step_stone": ("step", .25, 195, 110, .74, .002, .17),
    "step_sand": ("step", .36, 105, 54, .88, .012, .29),
    "step_shallow_water": ("splash", .42, 250, 90, .82, .002, .32),
    # Hinges and latches have different material signatures.
    "door_wood_open": ("creak", .92, 175, 390, .42, .025, .74),
    "door_wood_close": ("thunk", .52, 118, 52, .48, .002, .42),
    "door_metal_open": ("creak", 1.10, 560, 210, .55, .01, .91),
    "door_metal_close": ("clang", .72, 510, 160, .32, .001, .65),
    "gate_open": ("creak", 1.0, 265, 530, .62, .006, .83),
    "chest_open": ("creak", .72, 220, 520, .44, .012, .58),
    "chest_close": ("thunk", .38, 165, 72, .35, .001, .30),
    # World and object interactions.
    "pickup_coin": ("sparkle", .55, 820, 1480, .08, .002, .48),
    "pickup_item": ("sparkle", .48, 540, 920, .12, .003, .39),
    "axe_wood_chop": ("impact", .48, 145, 66, .72, .001, .36),
    "pickaxe_stone": ("impact", .42, 390, 125, .53, .001, .33),
    "fence_rattle": ("rattle", .55, 390, 240, .82, .001, .43),
    "campfire_pop": ("pop", .20, 800, 170, .88, .001, .14),
    # Natural ambience loops are intentionally long and softly evolving.
    "wind_open_field": ("ambience", 7.0, 95, 72, .94, .9, 5.2),
    "wind_forest_canopy": ("ambience", 8.0, 180, 95, .96, 1.1, 6.0),
    "forest_birds": ("birds", 5.0, 1100, 1780, .16, .04, 4.0),
    "river_bank": ("ambience", 7.0, 330, 210, .92, .8, 5.5),
    "rain_roof": ("ambience", 7.0, 720, 440, .94, .5, 5.8),
    "night_crickets": ("crickets", 6.0, 2900, 3500, .12, .12, 4.8),
    "city_distant": ("ambience", 7.0, 125, 145, .82, .7, 5.4),
    # Vehicle loops and starts; engine pitch follows an imperfect rev curve.
    "car_start": ("engine_start", 1.15, 58, 112, .48, .015, .88),
    "car_idle": ("engine", 2.2, 54, 59, .25, .12, 1.8),
    "car_passby": ("passby", 2.8, 95, 37, .72, .12, 2.25),
    "bike_pedal": ("cycle", 1.2, 190, 245, .32, .025, .92),
    "scooter_engine": ("engine", 1.7, 125, 205, .33, .05, 1.35),
    "truck_idle": ("engine", 2.4, 42, 47, .40, .15, 2.0),
    "hover_start": ("sci_fi_start", 1.6, 90, 630, .42, .02, 1.3),
    "hover_drive": ("sci_fi_loop", 2.4, 155, 260, .52, .12, 1.9),
    "speeder_passby": ("passby", 2.4, 820, 120, .50, .04, 2.0),
    # Clearly stylized, non-realistic game weapon cues.
    "sword_swing": ("swing", .42, 720, 160, .82, .001, .34),
    "sword_clash": ("clang", .55, 820, 280, .25, .001, .49),
    "bow_release": ("twang", .38, 440, 190, .30, .001, .29),
    "magic_cast": ("sparkle", .82, 320, 1250, .30, .01, .69),
    "sci_fi_pulse": ("laser", .48, 1150, 190, .28, .001, .39),
    "soft_impact": ("impact", .24, 180, 70, .62, .001, .18),
    "npc_notice": ("blip", .28, 610, 910, .06, .002, .22),
    "npc_dismiss": ("blip", .32, 660, 350, .07, .002, .25),
}

def smooth(x: float) -> float:
    x=max(0.0,min(1.0,x)); return x*x*(3-2*x)

def render(name: str, spec: tuple, variation: int) -> list[float]:
    family,duration,p0,p1,noise_mix,attack,decay=spec
    rng=random.Random(f"field-audio:{name}:{variation}")
    n=int(RATE*duration); out=[0.0]*n
    # Each take gets its own subtle timing, pitch, and texture—not merely loudness.
    p0 *= rng.uniform(.94,1.065); p1 *= rng.uniform(.92,1.08)
    phase=rng.random()*math.tau
    grit=rng.uniform(.72,1.28)
    pulse_rate=rng.uniform(3.0,7.0)
    noise_state=0.0
    for i in range(n):
        t=i/RATE; x=i/max(1,n-1)
        env=min(1.0,t/max(.001,attack)) if t<attack else math.exp(-max(0,t-attack)/max(.02,decay))
        if family in ("ambience","birds","crickets"):
            env *= min(1.0,t/max(.1,attack))*min(1.0,(duration-t)/max(.2,duration-decay))
        curve=x*x*(3-2*x)
        freq=p0+(p1-p0)*curve
        if family in ("engine","engine_start","sci_fi_start","sci_fi_loop"):
            freq *= 1 + .035*math.sin(t*pulse_rate*math.tau) + .018*math.sin(t*1.71*math.tau+phase)
        if family=="passby":
            freq *= 1.0 + .22*math.sin(math.pi*x)
            env *= max(.04, math.sin(math.pi*x))**.8
        # Low-pass-ish colored noise gives different tactile material textures.
        white=rng.uniform(-1,1)
        noise_state=noise_state*.76+white*.24
        grit_sample=(white*(1-grit*.35)+noise_state*grit*.35)
        tone=math.sin(phase+math.tau*freq*t)
        overtone=math.sin(phase*.7+math.tau*(freq*1.503)*t)*.28
        sub=math.sin(phase*1.3+math.tau*(freq*.49)*t)*.24
        if family in ("sparkle","birds","crickets"):
            tone += math.sin(phase+math.tau*freq*2.01*t)*.35
        if family in ("creak","swing","splash"):
            noise_mix=min(.96,noise_mix + .14*math.sin(t*31+phase)**2)
        if family in ("impact","thunk","clang","pop"):
            env *= (1+.24*math.sin(t*85+phase)) if t<.08 else 1
        if family=="sci_fi_loop":
            tone=math.sin(phase+math.tau*freq*t)+.25*math.sin(phase+math.tau*freq*1.414*t)
        sample=(tone*(1-noise_mix)+grit_sample*noise_mix+overtone+sub*.35)*env
        out[i]=sample
    # Sparse echoes: useful spatial cue, never a long muddy reverb tail.
    if family in ("clang","sparkle","impact","magic_cast","sci_fi_start","laser"):
        dry=out[:]
        for delay,gain in ((int(.055*RATE),.18),(int(.103*RATE),.09)):
            for i in range(delay,n): out[i]+=dry[i-delay]*gain
    peak=max((abs(x) for x in out),default=1) or 1
    scale=.88/peak
    return [max(-1,min(1,x*scale)) for x in out]

def write_wav(path: Path, samples: list[float]) -> None:
    path.parent.mkdir(parents=True,exist_ok=True)
    with wave.open(str(path),"wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(RATE)
        f.writeframes(b"".join(struct.pack("<h",int(s*32767)) for s in samples))

def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",default="assets/audio/generated",help="output folder")
    parser.add_argument("--variations",type=int,default=4,help="takes per cue (1–32)")
    args=parser.parse_args(); count=max(1,min(32,args.variations)); out=Path(args.out)
    for name,spec in CUES.items():
        for take in range(1,count+1):
            write_wav(out/f"{name}_{take:02d}.wav",render(name,spec,take))
    print(f"Rendered {len(CUES)*count} WAV files to {out.resolve()} ({RATE} Hz, 16-bit mono).")

if __name__=="__main__": main()
