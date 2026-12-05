# Game audio workshop

This pack takes a more designed, less repetitive approach than one generic noise burst per event. It provides **42 hand-tuned cue recipes** and renders four reproducible takes per cue (168 WAVs by default). Variants change pitch, phase, noise texture, and timing; cues combine tone, colored noise, evolving envelopes, engine modulation, and short early reflections where appropriate.

## Listen right away

Open `audio-workshop.html` in a modern browser and tap the cue buttons. It uses the Web Audio API to synthesize preview sounds on demand, with slight variation on each play. No external files or libraries are needed. Start with a low volume; ambience is designed to be listened to quietly.

## Render actual WAV assets

Python 3, no pip installs or third-party packages:

```bash
python tools/generate_game_audio.py
```

This creates `assets/audio/generated/` with 168 `.wav` takes (42 cues × 4 variations), 22,050 Hz, 16-bit mono. You can change the number of takes or output path:

```bash
python tools/generate_game_audio.py --variations 8 --out assets/audio/my-game
```

## Cue families

- **Movement:** grass, gravel, wood, stone, sand, and shallow-water footsteps.
- **Interaction:** wooden/metal doors, gate and chest open/close, coin/item pickup, chopping, mining, fence rattle, campfire pop.
- **World beds:** open-field and forest wind, birds, river, rain on a roof, crickets, distant city.
- **Vehicles:** car start/idle/pass-by, bike pedal, scooter and truck engines, hover start/drive, sci-fi speeder pass-by.
- **Combat/game feedback:** sword swing/clash, bow release, magic cast, stylized sci-fi pulse, soft impact, NPC notice/dismiss.

## Integrating

Use the manifest for event names and files. Pick a random take per event, and avoid restarting ambience on every frame: loop a long bed, fade between areas, and crossfade with a little randomized start offset. The files are deliberately stylized game audio, not field recordings or realistic weapon recordings. They are generated procedural sounds, not AI voice/music or recorded Foley; adjust the recipes and layer real licensed recordings if your game needs a more organic signature.
