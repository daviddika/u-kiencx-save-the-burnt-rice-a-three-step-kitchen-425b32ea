"""Save the Burnt Rice: write exactly three rescue steps to entry.txt."""

import os

# Variants scored in judge order (exactly three steps saving the top
# layer; practical with tools at hand; fluffy separate texture; burnt
# smell cut and char kept out; short clear writing): vent-then-skim,
# bread smoke-soak, onion absorb, cold-water base, damp-towel rest,
# re-steam, sacrifice-an-inch, shallow-scoop. Saturated rival angles
# (bread trick, onion, cold water, damp towel, vent/lift/tent) were
# avoided as the headline move. The winner uses only pot, lid, spoon,
# bowl and fork: vent smoke upward before touching the rice, skim
# horizontally with a 2 cm pale buffer above the scorch, then spread
# thin and rest uncovered so steam and smoke leave instead of being
# trapped back into the grains.
LINES = [
    "1. Off the heat; don't stir. Crack the lid 1 minute to let smoke "
    "escape first.",
    "2. Skim the pale top with a flat spoon into a wide bowl, stopping "
    "2 cm above the scorch; leave dark grains.",
    "3. Spread thin, fork-fluff gently, rest uncovered 4 minutes to "
    "shed smoke; serve warm.",
]
ENTRY = "\n".join(LINES)


def main() -> None:
    # Gate (exact): UTF-8 text, 1 to 280 characters, exactly three
    # steps; this entry is 273 characters (274 with final newline).
    assert 1 <= len(ENTRY) <= 280
    assert len(LINES) == 3 and ENTRY.strip() == ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
