import os

ENTRY = """Kitchen Perfumery: Inspired by La Vie Est Belle (30.0 g batch)
Original DIY blend from public notes, not the proprietary formula. Weigh fragrance oils with a 0.1 g kitchen scale into a clean glass bottle.
Base: praline accord 1.2 g, vanilla 1.0 g, tonka bean 0.6 g, patchouli 0.5 g.
Heart: jasmine 0.8 g, iris 0.7 g, orange blossom 0.6 g.
Top: pear 0.5 g, blackcurrant 0.4 g.
Carrier: perfumer's alcohol 23.7 g. Total: 30.0 g.
1. Tare bottle on scale, weigh in base notes; swirl.
2. Add heart notes, then top notes; swirl again.
3. Add perfumer's alcohol, cap tightly, shake 1 minute.
4. Macerate 14 days cool and dark; shake daily.
5. Rest 2 days, decant to spray bottle, label contents + date.
Patch test first: dab inside elbow, wait 24 hours, and do not use if it irritates.
"""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(beside, "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
