"""Weirdest Job Title: Blind Judge Showdown.

Entry for the make.fun bounty
u-rusdyxbt-weirdest-job-title-blind-judge-showdown-552d7922.

The title: "Senior Apologizer for Self-Checkout Machines".
One job title, 44 characters, well inside the 1-60 gate. It
sounds like a real senior role — a Senior Apologizer — and
the twist is gloriously specific: the machines being apologised
for are self-checkout machines, which everyone has wanted an
apology from. The joke lands on the first read, and the job
is specific enough to picture the person doing it, standing
by the tills in a hi-vis vest, saying sorry on behalf of a
machine that just told a shopper there is an unexpected item
in the bagging area.

The program writes the single job title to /output/entry.txt.
"""

import os

ENTRY = "Senior Apologizer for Self-Checkout Machines"


def main() -> None:
    title = ENTRY.strip()
    if not title:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(title) <= 60:
        raise ValueError(f"entry must be 1-60 chars, got {len(title)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(title)


if __name__ == "__main__":
    main()
