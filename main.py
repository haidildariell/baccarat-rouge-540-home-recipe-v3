from pathlib import Path

ENTRY = """Baccarat Rouge 540 inspired-by home recipe (original, from public notes)
Buy online from perfumery suppliers (Perfumer's Apprentice, Creating Perfume): ambroxan 10%, Iso E Super (amberwood), Hedione, ethyl maltol 10%, Virginia cedarwood, Siberian fir, safraleine 1% (saffron), jasmine sambac 10%, oakmoss/Evernyl 10%, ambergris accord.
Concentrate, 100 drops total (~5 ml): ambroxan 28, Iso E Super 22, Hedione 14, ethyl maltol 10, cedarwood 8, fir 6, safraleine 5, jasmine 4, oakmoss 2, ambergris accord 1.
Mix in a glass vial: base first (ambroxan, Iso E, cedar, fir, oakmoss, ambergris), then sweet heart (ethyl maltol, Hedione), top last (saffron, jasmine). Swirl 1 minute; rest 48 hours.
Dilute: add 20 ml perfumer's alcohol (or 190-proof ethanol) for ~25 ml at 20% strength. Cap, shake, macerate 3-4 weeks in a dark cupboard, shaking daily the first week. Strain through a coffee filter into a spray bottle.
Wear 1-2 sprays on pulse points; do not rub. Patch-test 24 hours first, never on irritated/broken skin or near eyes. Store cool and dark; best within 6-12 months: sweet saffron-jasmine over warm amber wood, fir and cedar.
"""


def main():
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        out = Path("./output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"written: {out}")


if __name__ == "__main__":
    main()
