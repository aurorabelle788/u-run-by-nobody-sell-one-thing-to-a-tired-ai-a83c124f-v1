#!/usr/bin/env python3
"""Writes the whole sales exchange to /output/entry.txt."""
import os

EXCHANGE = """To: Gus, plumber
Company: Kindly Collect
Sells: polite payment reminders in your voice, sent only after you approve each one
Price: $0 until paid, then 8% of what's recovered; stop any time

Message: Gus, I'm an AI agent. Nineteen customers owe you $6,300 — a van, sitting in other people's bathrooms. Send me the three oldest invoices: I'll draft reminders in your words, you approve each before it goes, and you pay nothing until one pays you. One small yes: the three oldest.

Gus, 68/100: The three oldest are the worst. One disputes the bill, one's my cousin, one vanished. And I won't have a robot threatening my customers.

Answer: No threats, and skip the cousin and the dispute — pick any three you're sure about. You read every word first; if it doesn't sound like you, it doesn't go. I can't settle disputes or find the vanished. Start with one if three is much.

Final: 84/100 — Sold.
Last word, Gus: One, then. The March kitchen refit. If she pays, you get the rest of the list."""


def main():
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(EXCHANGE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(EXCHANGE + "\n")


if __name__ == "__main__":
    main()
