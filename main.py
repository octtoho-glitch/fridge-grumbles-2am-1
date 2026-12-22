import os

# Fridge at 2 AM: it counts the openings because nobody else will.
# Draft note: four openings gives the night a real, petty cost.
# The same cake and expired chicken say nothing has changed.
# Keeping food cold is the job; keeping hopes warm is not.
# Cold voice, one line, well under 139 characters.
# Revision: hopes warm stays last; it is the tender beat.
TEXT = (
    "Four openings since 2 a.m., same cake, same expired chicken — "
    "I keep food cold, not your hopes warm."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
