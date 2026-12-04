"""Schritt 4: Weiterzaehlen -- mit einem eigenen Einzelbefehl.

Zeigt, wie man mit derselben "Kiste" (Umgebung) eine neue, kleine Aufgabe
loest: nicht nur 1-10, sondern ab einer selbst gewaehlten Zahl weiterzaehlen.

    uv run lektionen/01_zahlen_kiste/skripte/schritt4_weiterzaehlen.py
    uv run lektionen/01_zahlen_kiste/skripte/schritt4_weiterzaehlen.py 20
    uv run lektionen/01_zahlen_kiste/skripte/schritt4_weiterzaehlen.py 5 15
"""

from __future__ import annotations

import sys
import time

PAUSE_SEKUNDEN = 0.4


def lies_start_und_ende(argv: list[str]) -> tuple[int, int]:
    """Liest Start/Ende aus den Kommandozeilen-Argumenten.

    Ein Argument: Startzahl, 10 Schritte weiter.
    Zwei Argumente: Start- und Endzahl.
    Keine Argumente: 11 bis 20 (Fortsetzung von Lektion-Schritt 3).
    """
    if len(argv) >= 2:
        return int(argv[0]), int(argv[1])
    if len(argv) == 1:
        start = int(argv[0])
        return start, start + 9
    return 11, 20


def main() -> None:
    try:
        from buntstift import male_zahl
    except ImportError:
        male_zahl = str  # type: ignore[assignment]

    start, ende = lies_start_und_ende(sys.argv[1:])
    print(f"Ich zaehle weiter von {start} bis {ende} ...")
    for zahl in range(start, ende + 1):
        print(male_zahl(zahl))
        time.sleep(PAUSE_SEKUNDEN)
    print("Fertig! 🎉")


if __name__ == "__main__":
    main()
