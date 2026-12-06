import os

LINES = [
    "LOCKED ANIMATION: same cat, sound, look per scene.",
    "CHAIN: Flux sheet>stills>Kling img2vid>ElevenLabs>CapCut.",
    "CHARACTER LOCK: sheet (front/side/back) as @Milo ref image every clip, never text-only.",
    "IDENTITY verbatim: 'Milo, orange tabby, big green eyes, blue knitted scarf.' Seed 2711 fixed.",
    "TEMPLATE: [identity]+[action]+[weather]+[push-in]+'Pixar 3D, warm light, smooth, no morph.'",
    "SETTINGS: 9:16 1080x1920, 24fps, 5s/clip, low creativity/motion, high ref weight.",
    "SOUND LOCK: one ElevenLabs voice ID, Milo's meow reused; rain -18dB, C-major piano 72bpm, 4-note motif.",
    "WORKFLOW: lock sheet/seed>stills>animate>voice/SFX/music>QC; redo drifted clip only.",
    "S1: identity+'walks alone in gentle rain, unlit lantern in paw.' Rain+piano in.",
    "S2: same seed/ref+'lantern lights warm gold, rain to sparkles, eyes wide.' Chime; motif lifts.",
    "S3: same seed/ref+'shares light with friends under one umbrella.' Motif resolves.",
    "CARRY: end frame opens next clip; seed/sheet/voice frozen, action+light change.",
]


def main():
    text = "\n".join(LINES) + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
