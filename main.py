"""Your Wallet the Day After Payday: One Honest Line.

Writes one wallet-voiced line to /output/entry.txt.
Deterministic, offline, standard library only.
"""

import os

ENTRY = (
    "Rent took $1,450 before breakfast; then three forgotten subscriptions "
    "— gym $49, cloud storage $11.99, meditation app $69.99 — finished me. "
    "I am calm, fit, and storing nothing."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, one line.
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
