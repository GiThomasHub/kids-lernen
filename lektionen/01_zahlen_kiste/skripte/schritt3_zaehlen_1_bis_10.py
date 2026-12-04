"""Schritt 3: Zahlen 1 bis 10 zaehlen -- bunt, Zahl fuer Zahl.

    uv run lektionen/01_zahlen_kiste/skripte/schritt3_zaehlen_1_bis_10.py

Braucht den Buntstift aus der Kiste (siehe schritt1/schritt2). Ist er nicht
da, fuehrt das Skript trotzdem etwas Sinnvolles vor: die Zahlen ganz normal,
ohne Farbe -- und sagt dazu, was fehlt.
"""

from __future__ import annotations

import time

START = 1
ENDE = 10
PAUSE_SEKUNDEN = 0.4


def main() -> None:
    try:
        from buntstift import male_zahl
    except ImportError:
        print("(Kein Buntstift in der Kiste -- ich zaehle trotzdem, nur nicht bunt.)")
        male_zahl = str  # type: ignore[assignment]

    print("Ich zaehle von", START, "bis", ENDE, "...")
    for zahl in range(START, ENDE + 1):
        print(male_zahl(zahl))
        time.sleep(PAUSE_SEKUNDEN)
    print("Fertig! 🎉")


if __name__ == "__main__":
    main()
