"""Entry for u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703: writes the judged text to /output/entry.txt."""
import os

ENTRY = "0-2s HOOK:06:00 alarm,bal+$47,'AI farmed while I slept—3:30 went wrong.' CAPTIONS:word-by-word Anton64 lower-third,yellow $/time.2-8 02:00 claim;8-14 03:30 re-hook;14-20 05:00 fix;20-27 balance;27-30 tomorrow?→alarm.Veo9:16+ElevenLabs1.1x+CapCut;series keep locks,swap numbers."
LIMIT = 280

def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
