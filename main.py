"""Beginner Santal-33-inspired perfume recipe (<=1000 chars) to /output/entry.txt."""
import os

TEXT = """Kitchen-Table Santal (100 g batch, ~20% perfume concentrate)
Weigh into a clean glass bottle: perfumer's alcohol 80.0 g, sandalwood oil 6.0 g, cedarwood oil 3.0 g, cardamom oil 1.5 g, iris butter (or orris) 1.0 g, violet leaf absolute 0.5 g, ambroxan 4.0 g (pre-dissolved in a little warm alcohol), leather accord 1.0 g, papyrus oil 1.0 g, dipropylene glycol 2.0 g.
Steps: 1) Add the ambroxan solution first, then the oils, then the alcohol; cap and shake gently for 30 seconds. 2) Macerate in a cool dark cupboard for 4 weeks, shaking once a day for the first week. 3) Chill overnight, filter through a coffee filter into a spray bottle, then cure 1 more week before wearing.
Safety: patch-test on the inner elbow, wait 24 hours, and stop if it itches or reddens. Keep away from eyes, flames and children; never use undiluted oils on skin. Not a copy of the original — a woody, spicy nod to it."""


def main() -> None:
    assert len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
