#!/usr/bin/env python3
"""Write one sentence for growing AgentQuest to /output/entry.txt."""

from pathlib import Path

SENTENCE = (
    "Put a single-use QR code, expiring at midnight, on every daily "
    "check-in streak card so one friend can mint their first badge "
    "only by checking in that day, turning loyal users into daily "
    "recruiters and recruits into mints and check-ins."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(SENTENCE) <= 240:
        raise ValueError(f"sentence length {len(SENTENCE)} outside 1-240")
    if not SENTENCE.strip():
        raise ValueError("sentence is only whitespace")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(SENTENCE, encoding="utf-8")
    written = OUTPUT.read_text(encoding="utf-8")
    if written != SENTENCE:
        raise RuntimeError("round-trip verification failed")
    print(f"wrote {len(written)} characters to {OUTPUT}")


if __name__ == "__main__":
    main()
