"""buntstift -- ein Mini-Lernpaket, das Zahlen fuer die Konsole einfaerbt.

Existiert nur fuer die Lektionen in diesem Repo (siehe lektionen/01_zahlen_kiste).
"""

from __future__ import annotations

_FARBEN = [
    "\033[91m",  # rot
    "\033[93m",  # gelb
    "\033[92m",  # gruen
    "\033[96m",  # tuerkis
    "\033[94m",  # blau
    "\033[95m",  # pink
]
_RESET = "\033[0m"

__all__ = ["male_zahl", "stift_bereit"]


def male_zahl(zahl: int) -> str:
    """Gibt eine Zahl als bunten Text fuer die Konsole zurueck.

    Jede Zahl bekommt reihum eine andere Farbe -- rein zur Freude beim Zaehlen,
    keine tiefere Logik dahinter.
    """
    farbe = _FARBEN[zahl % len(_FARBEN)]
    return f"{farbe}{zahl}{_RESET}"


def stift_bereit() -> str:
    """Kleiner Gruss, den die Skripte zeigen, sobald der Import geklappt hat."""
    return "🖍️  Der Buntstift ist in der Kiste -- los geht's!"
