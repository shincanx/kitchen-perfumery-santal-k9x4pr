"""Kitchen-scale Santal-inspired formula, written as a weighing exercise.

The design problem I set myself was not copying a famous perfume note list,
but making the smoky, leathery edge weighable on a home scale. Birch tar,
isobutyl quinoline and cypriol are far too assertive to dose neat into a
two-gram concentrate: one heavy drop would bury the sandalwood and could
irritate skin. So those three enter only as 1% stock dilutions in perfumer's
alcohol, weighed like everything else, which keeps their real contribution
at trace level while still letting a kitchen perfumer measure them honestly.

The creamy centre is sandalwood oil reinforced with Polysantol, because
natural sandalwood alone reads thin once diluted to a wearable strength.
Iso E Super and cedarwood supply the dry, airy wood frame, Ambroxan gives
warmth and staying power, and Cashmeran rounds the edges so nothing feels
sharp. Iris butter and a little violet leaf form a powdery-green heart,
and cardamom is the single bright top note, kept small so the opening
smells spiced rather than medicinal.

Every gram below was summed by hand: the concentrate totals exactly
2.00 g, and with 8.00 g of perfumer's alcohol the finished bottle is a
10.00 g eau de parfum at 20% concentration.
"""

import os

ENTRY = """Smoke-and-Hide Santal, Weighed in Pre-Dilutions (10 g EDP)
2.00 g concentrate + 8.00 g perfumer's alcohol = 10.00 g EDP (20%). Pre-dilute birch tar, isobutyl quinoline and cypriol to 1% in alcohol; never neat.
Top: cardamom oil 0.12 g.
Heart: iris butter 0.10 g, violet leaf absolute 0.04 g.
Base: sandalwood oil 0.62 g, Polysantol 0.28 g, Iso E Super 0.30 g, cedarwood oil 0.18 g, Ambroxan 0.12 g, Cashmeran 0.10 g, cypriol 1% 0.06 g, birch tar 1% 0.04 g, isobutyl quinoline 1% 0.04 g (sum 2.00 g).
Method: warm vial to melt iris butter, Ambroxan and Cashmeran into Iso E Super. Add base, then heart, then top, 1% dilutions last, dropwise. Add alcohol, shake, macerate 14-21 days dark/cool, shaking daily; paper-filter only if cloudy. Creamy sandalwood leads, cedar dries it, smoke/leather trace.
Safety: patch-test a drop inside elbow, wait 24 h, stop if irritated. Avoid broken skin and eyes. Flammable—no flame; store sealed away from heat/children."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
