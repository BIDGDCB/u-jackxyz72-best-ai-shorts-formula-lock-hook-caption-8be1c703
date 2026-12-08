"""Entry for u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.

A locked AI-shorts formula written to /output/entry.txt, packed to the
280-character limit on purpose: 0-2s hook (alarm, balance, open loop),
caption lock (word-by-word Anton 64 lower-third, yellow money/times),
timed beats with a mid-video re-hook, an ending that loops to the alarm,
and the named Veo/ElevenLabs/CapCut chain. Series rule: keep the locks,
swap only the numbers. The assert enforces the limit before writing.

Design note (revision): the re-hook sits at 8-14s, just before the usual
mid-short drop-off, and it re-opens the hook's 3:30 question rather than
adding a new one, so viewers who stayed for the answer get it at 14-20s
instead of feeling baited. Yellow is reserved for money and times only —
the two things a muted viewer scans for.
"""
import os

ENTRY = "0-2s HOOK:06:00 alarm,bal+$47,'AI farmed while I slept—3:30 went wrong.' CAPTIONS:word-by-word Anton64 lower-third,yellow $/time.2-8 02:00 claim;8-14 03:30 re-hook;14-20 05:00 fix;20-27 balance;27-30 tomorrow?→alarm.Veo9:16+ElevenLabs1.1x+CapCut;series keep locks,swap numbers."
LIMIT = 280

def main() -> None:
    # ENTRY is written verbatim (UTF-8 for the em-dash and arrow, no trailing
    # newline) so the judged formula matches the 277-character count here.
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
