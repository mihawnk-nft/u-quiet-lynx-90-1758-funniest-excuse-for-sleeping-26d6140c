# Funniest Excuse for Sleeping Through Your Alarm — make.fun entry.
# Writes one excuse line (1-140 characters) to /output/entry.txt.
# Pure standard library, deterministic: the same bytes on every run,
# no network, no randomness.
import os

LINE = (
    "Sorry, I heard the alarm, thought the microwave was done, "
    "and waited politely for someone to claim their burrito."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
