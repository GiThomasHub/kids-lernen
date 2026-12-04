"""Schritt 2: Nachschauen, was in der Kiste ist.

Ein kleiner Status-Check -- lass ihn VOR und NACH `uv add buntstift` laufen,
damit das Kind den Unterschied sofort sieht:

    uv remove buntstift
    uv run lektionen/01_zahlen_kiste/skripte/schritt2_pruefen.py   # -> leer
    uv add buntstift
    uv run lektionen/01_zahlen_kiste/skripte/schritt2_pruefen.py   # -> da!
"""

from __future__ import annotations


def main() -> None:
    try:
        import buntstift
    except ImportError:
        print("📦  Kiste: [ leer ]")
        print("    Noch kein Buntstift da. Hol ihn mit: uv add buntstift")
        return

    print("📦  Kiste: [ 🖍️ Buntstift ]")
    print(f"    {buntstift.stift_bereit()}")


if __name__ == "__main__":
    main()
