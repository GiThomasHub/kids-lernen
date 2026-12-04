"""Schritt 1: Die leere Kiste.

Vorfuehrung (einmalig, bevor du dieses Skript dem Kind zeigst):
    uv remove buntstift     # stellt absichtlich den Ausgangszustand her
    uv run lektionen/01_zahlen_kiste/skripte/schritt1_leere_kiste.py

Dieses Skript will Zahlen BUNT aufschreiben. Dafuer braucht es den
"Buntstift" (das Paket `buntstift`). Ist der nicht in der Kiste (= im
Projekt noch nicht mit `uv add buntstift` hinzugefuegt), sagt der Computer
freundlich Bescheid -- statt einer kryptischen Fehlermeldung.
"""

from __future__ import annotations


def main() -> None:
    try:
        import buntstift  # noqa: F401  (wir pruefen nur, ob die Kiste ihn hat)
    except ImportError:
        print("🧰  Ich schaue in meine Kiste ...")
        print("😕  Kein Buntstift drin! Ohne ihn kann ich nicht bunt schreiben.")
        print()
        print("    Sag mir: uv add buntstift")
        print("    Dann hole ich ihn mir und wir malen die Zahlen bunt!")
        return

    print("🖍️  Ich habe einen Buntstift gefunden -- aber dieses Skript hier")
    print("    zeigt nur, ob die Kiste ihn hat. Weiter geht's mit Schritt 3:")
    print("    uv run lektionen/01_zahlen_kiste/skripte/schritt3_zaehlen_1_bis_10.py")


if __name__ == "__main__":
    main()
