"""Schritt 5: Rueckwaerts zaehlen -- derselbe Trick, andere Richtung.

Zeigt dem Kind: Der Computer macht nicht "automatisch das Richtige", er macht
genau das, was im Skript steht -- schon eine kleine Aenderung (range rueckwaerts
statt vorwaerts) aendert alles.

    uv run lektionen/01_zahlen_kiste/skripte/schritt5_rueckwaerts.py
    uv run lektionen/01_zahlen_kiste/skripte/schritt5_rueckwaerts.py 5
"""

from __future__ import annotations

import sys
import time

PAUSE_SEKUNDEN = 0.5


def main() -> None:
    try:
        from buntstift import male_zahl
    except ImportError:
        male_zahl = str  # type: ignore[assignment]

    start = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    print(f"Countdown von {start} ...")
    for zahl in range(start, 0, -1):
        print(male_zahl(zahl))
        time.sleep(PAUSE_SEKUNDEN)
    print("🚀 Start!")


if __name__ == "__main__":
    main()
