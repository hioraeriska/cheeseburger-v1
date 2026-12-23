import os

LINE = (
    "Sear a thin 45g beef patty 40s/side, salt-pepper, melt American "
    "cheese on top; soft toasted bun, ketchup, mustard, 2 pickles, "
    "diced onion; wrap 60s to steam."
)


def main():
    assert 1 <= len(LINE) <= 160
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
