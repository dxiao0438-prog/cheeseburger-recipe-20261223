import os

LINE = (
    "Toast a sesame bun; smash-sear a thin 45g beef patty 60s a side, melt American cheese on top, "
    "add 2 pickles, minced onion, ketchup, mustard; close, eat hot."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
