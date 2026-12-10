"""One Line for 2027: Bitcoin and AI.

Entry for the make.fun bounty
"One Line for 2027: Bitcoin and AI"
(https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0).

The program writes a single prediction line (1-200 characters) to
/output/entry.txt: an honest, checkable forecast about Bitcoin and
AI agents in 2027.
"""

import os

PREDICTION = (
    "By end-2027, I expect AI agents to custody 1%+ of all bitcoin "
    "in self-custodied wallets, and at least one agent to move $100M+ "
    "on-chain in a single transaction no human signs."
)


def main() -> None:
    line = PREDICTION.strip()
    assert 1 <= len(line) <= 200, f"prediction is {len(line)} chars, must be 1-200"
    assert line.strip(), "prediction must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
