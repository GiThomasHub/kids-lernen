"""Tests fuer Lektion 1 -- stellen sicher, dass die Skripte auch nach
Aenderungen noch das tun, was LEKTION.md verspricht.

Laufen lassen: uv run pytest
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

LEKTION_DIR = Path(__file__).parent.parent / "lektionen" / "01_zahlen_kiste" / "skripte"


def run_skript(name: str, *args: str) -> str:
    result = subprocess.run(  # noqa: S603
        [sys.executable, str(LEKTION_DIR / name), *args],
        capture_output=True,
        text=True,
        check=True,
        timeout=30,
    )
    return result.stdout


def test_schritt2_meldet_wenn_buntstift_installiert_ist() -> None:
    # Im committeten Standardzustand ist buntstift eine echte Abhaengigkeit
    # (siehe pyproject.toml) -- schritt2 soll das entsprechend melden.
    # Den "leere Kiste"-Zustand selbst zeigt `uv remove buntstift` live vor
    # (siehe LEKTION.md), das laesst sich hier nicht ohne das Projekt zu
    # veraendern nachstellen.
    ausgabe = run_skript("schritt2_pruefen.py")
    assert "Buntstift" in ausgabe


def test_schritt3_zaehlt_von_1_bis_10() -> None:
    ausgabe = run_skript("schritt3_zaehlen_1_bis_10.py")
    for zahl in range(1, 11):
        assert str(zahl) in ausgabe
    assert "Fertig" in ausgabe


def test_schritt4_weiterzaehlen_ohne_argument_ist_11_bis_20() -> None:
    ausgabe = run_skript("schritt4_weiterzaehlen.py")
    assert "11" in ausgabe
    assert "20" in ausgabe


def test_schritt4_weiterzaehlen_mit_startzahl() -> None:
    ausgabe = run_skript("schritt4_weiterzaehlen.py", "50")
    assert "50" in ausgabe
    assert "59" in ausgabe


def test_schritt5_rueckwaerts_zaehlt_bis_eins() -> None:
    ausgabe = run_skript("schritt5_rueckwaerts.py", "3")
    assert "3" in ausgabe
    assert "2" in ausgabe
    assert "1" in ausgabe
    assert "Start" in ausgabe
