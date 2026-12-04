---
description: Führt die komplette Testsuite aus und ordnet Fehlschläge ein. Nutze dies bei "lauf mal die Tests", "sind die Tests grün", vor einem Release oder nach grösseren Änderungen.
allowed-tools: Bash(uv run pytest*)
---

Führe `uv run pytest` aus.

- Alles grün: eine Zeile Bestätigung mit der Anzahl Tests.
- Fehlschläge: pro Fehler die Testdatei, die erwartete und die tatsächliche
  Ausgabe sowie die wahrscheinliche Ursache. Repariere nichts ungefragt —
  schlage die Korrektur vor und frage nach.
