---
description: Legt eine neue Lektion aus der Vorlage (lektionen/00_vorlage) an, mit nächster freier Nummer, LEKTION.md-Skelett und erstem Beispiel-Skript. Nutze dies, wenn eine neue Lektion, ein neuer Lernschritt oder ein neues Beispiel-Thema zum Projekt hinzugefügt werden soll.
argument-hint: "<kurzname> [thema]"
---

## Bestehende Lektionen

!`ls lektionen/`

## Auftrag

Lege eine neue Lektion `lektionen/NN_$1/` an (`NN` = nächste freie
zweistellige Nummer nach der höchsten bestehenden, `$1` ist das erste
Argument aus `$ARGUMENTS`, als kurzer `snake_case`-Name).

1. `lektionen/00_vorlage/` komplett nach `lektionen/NN_$1/` kopieren.
2. `LEKTION.md` ausfüllen:
   - Titel, Zielgruppe, technisches Konzept passend zu `$2` (falls als
     zweites Argument mitgegeben — sonst kurz nachfragen, welches
     Programmier-/Technik-Thema die Lektion zeigen soll).
   - **Genau eine** Analogie — nicht mehrere Bilder mischen.
   - Ablauf mit echten `uv run lektionen/NN_$1/skripte/...`-Befehlen,
     passend zu den tatsächlich angelegten Skripten.
3. Skripte unter `skripte/` nach dem Schema `schrittN_<name>.py` anlegen,
   im Stil der bestehenden Lektionen (viel `print()`, kurze `time.sleep()`,
   kein unnötiger Abstraktionsgrad, Docstring am Dateianfang mit dem
   `uv run`-Befehl).
4. Braucht die Lektion ein eigenes Demo-Paket (wie `buntstift` in Lektion 1):
   - Neuen Ordner `pakete/<name>/` mit eigener `pyproject.toml` anlegen
     (Vorlage: `pakete/buntstift/pyproject.toml`).
   - In der Root-`pyproject.toml` unter `[tool.uv.workspace] members` und
     ggf. `[tool.uv.sources]` eintragen.
   - Kurz sagen, ob es wie bei Lektion 1 absichtlich **keine**
     Standardabhängigkeit werden soll (für eine "Paket fehlt"-Demo) oder
     sofort mit `uv add <name>` hinzugefügt wird.
5. Einen Test `tests/test_lektion_NN_$1.py` anlegen, der die neuen Skripte
   per Subprozess ausführt und die Ausgabe prüft (Vorbild:
   `tests/test_lektion_01_zahlen_kiste.py`).
6. `lektionen/README.md` — Tabelle "Lektionen bisher" um die neue Zeile
   ergänzen.
7. `uv run pytest` ausführen und das Ergebnis berichten.

Frage nach, falls `$ARGUMENTS` leer ist oder das Thema unklar bleibt, statt
etwas zu erfinden, das nicht zur Zielgruppe passt.
