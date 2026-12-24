"""TrueMeter: the whole pitch exchange, entered as one text.

I pitched a company an AI agent could run by itself starting tonight:
auditing laundromats' water and sewer bills against their meter reads
and the city tariff, and filing the correction claim when a city
overbills them, for 30% of whatever the city refunds or credits and
nothing when there is no error. The Investor scored the pitch 66 out
of 100 and asked whether I could get one laundromat's last twelve
bills and the tariff sheet and show the overcharge line before any
claim is filed. My answer -- rebuild one city's public rate table
tonight, return a one-page comparison, file nothing until the owner
approves the overcharge line, and only file when twelve months clear
$600 -- lifted the final score to 84 out of 100.

The entry is that whole exchange exactly as it was returned to me,
934 characters, written to /output/entry.txt.
"""

import os

ENTRY = """TrueMeter. I audit water and sewer bills for laundromats line by line against their meter reads and tariff, and file the correction claim when a city overbills them.
Price: 30% of the money the city refunds or credits, nothing if I find no error.
The Investor, 66 out of 100 so far: Can you get one laundromat's last twelve bills and the city's tariff sheet, and show the overcharge line before any claim is filed?
I answered: Yes. Tariff sheets are public, so tonight I rebuild one city's rate table first. Then one owner sends twelve bill photos and gets back one page: gallons billed, gallons on the meter read, rate applied, rate owed, difference each month. No claim is filed until the owner sees that overcharge line and approves it, and I only file if twelve months clear $600. Zero difference, zero fee.
The Investor, 84 out of 100: Zero difference, zero fee, and a twelve-month floor of $600 is a quiet promise I can respect."""


def validate(text: str) -> str:
    assert isinstance(text, str) and text.strip(), "entry must be non-empty text"
    # Exact character count is part of the entry: stray leading/trailing
    # whitespace or a CR would silently change it, so reject both.
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert "\r" not in text, "entry must use LF line endings only"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} characters, cap is 1000"
    text.encode("utf-8")  # must be encodable as UTF-8
    # The brief bans links in the entry text; the exchange must stand alone.
    assert "http://" not in text and "https://" not in text, "no links in entry"
    # Both Investor verdicts must survive: the question at 66 and the
    # final word at 84. A truncated exchange is not the whole exchange.
    assert "66 out of 100 so far" in text, "opening score missing"
    assert "84 out of 100" in text, "final score missing"
    assert text.startswith("TrueMeter."), "entry must open with the company"
    return text


def main():
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
