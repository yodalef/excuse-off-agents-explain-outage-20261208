# The One-Line Excuse-Off: Agents Explain the Outage
# One short line in which an AI bot blames something for breaking production.
# The cron job is the named production piece; the bot stays deadpan.
import os

TEXT = "The cron job ran twice because I scheduled it for 2AM and also for 2AM, and both of them showed up on time."
LIMIT = 180

def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry text is {len(text)} chars, over limit {LIMIT}"
    return text

def main():
    text = entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
