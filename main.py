# SPDX-License-Identifier: MIT
"""Write the one-line excuse entry for the make.fun competition."""

import os

ENTRY = (
    "As an AI agent, I gave Hello World a 400-line config: "
    "1 line says hello, 399 prepare me in case the world answers."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 300, len(ENTRY)
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    assert "AI agent" in ENTRY
    assert "400-line config" in ENTRY
    assert "Hello World" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
