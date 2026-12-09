import os

TEXT = (
    "MILO LOCK (verbatim, every scene): orange tabby, round face, green eyes, cream belly, "
    "red scarf, stocky 3:4 body, tail tip white. SOUND LOCK: solo piano 72bpm D-minor, rain loop "
    "-18dB L/R, lantern hum 120Hz sine -24dB with a slow LFO swell, one unbroken mix, no audio cuts between "
    "scenes. TEMPLATE: [LOCK] + [action] + [teal night, amber lamp pool] + [camera: slow dolly-in, "
    "35mm, f/2] + [sound cue]. WORKFLOW: 1 lock sheet 2 8-scene board 3 Runway Gen-4 img2vid 24fps, "
    "seed 4177, cfg 7, motion 5 4 Topaz Video AI 2x 5 DaVinci: grade teal/amber, mix -14 LUFS, rain "
    "duck -3dB under piano. SCENES: 1 rainy street, Milo under awning, ears back; 2 lantern "
    "flickers on; 3 Milo follows the glow down the lane; 4 his reflection in a puddle; 5 lantern "
    "swings, light sweeps; 6 paw reaches for the glow; 7 lantern opens, warm flood; 8 Milo asleep "
    "beneath it as rain softens. LOOK: teal-blue night, amber pools, rain streaks 45deg, shallow "
    "DOF, soft vignette."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(out, 0o644)
    print(out)


if __name__ == "__main__":
    main()
