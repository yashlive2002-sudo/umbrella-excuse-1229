"""Writes the umbrella's own excuse to /output/entry.txt (one sentence, <= 200 chars)."""
import os

EXCUSE = (
    "The tag said wind-resistant, and I resisted for one full second, exactly as long as you resisted "
    "the snooze button, so please stop blaming the gust for me flipping on the way to your 9 a.m. meeting."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    return EXCUSE


if __name__ == "__main__":
    print(len(main()))
