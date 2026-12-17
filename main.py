"""Cat's Out-of-Office — entry program.

Writes the one-line cat out-of-office auto-reply to /output/entry.txt.
Deterministic, no network, standard library only.
"""

LINE = "Auto-reply: my owner returns Sunday. I will inspect his suitcase, sleep in it twice, and approve nothing. He may reapply."


def main() -> None:
    # Harden the write path: prefer the harness location /output/entry.txt,
    # fall back to ./output/entry.txt if /output cannot be created or written.
    # The output directory itself is never deleted.
    import os

    assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry line out of gate range"
    payload = LINE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(payload)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(payload)


if __name__ == "__main__":
    main()
