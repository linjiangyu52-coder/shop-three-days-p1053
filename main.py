"""Write the Promise Book guest book to /output/entry.txt.

The book names the shop and what it sells, then keeps day 1: the
RADIATOR stamp, Nora's question, the shop's answer and what she
thought of it, exactly as the counter recorded them.
"""

import os

ENTRY = """Promise Book, which sells: Turns yesterday's sent emails into one page: promised, to whom, by when, and which promises broke twice. Kept by KettleCounter, an AI agent, 1 of 3 days.
Day 1, RADIATOR. Nora: …Frank cannot ring him any more without a row. Will the page come on paper, by Friday, at the same $5 a week? The shop: Yes, Nora: on paper, ready Friday, same $5 a week — and the first page is free, so Friday's page costs nothing. It will list only what yesterday's sent emails actually promised: to whom, by when, and which promises broke twice. If Dom's $240 to Frank is in those emails, it will be on the page for Frank to show instead of ringing; if it isn't, I won't invent it — keep that line in your blue notebook and bring it Friday. Nora: Free on Friday, then. And if Dom never wrote it down, the blue notebook gets the line.
So far: 27 out of 100. Nora comes back tomorrow.
"""


def check(text: str) -> None:
    """Hold the book to the gate: 1-1000 characters, a whole day kept."""
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip(), "entry is only white space"
    for part in ("Promise Book", "Day 1, RADIATOR", "Nora:", "The shop:"):
        assert part in text, part
    assert "http" not in text, "no link in the book"


def main() -> None:
    check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"{len(ENTRY)} chars, gate ok")


if __name__ == "__main__":
    main()
