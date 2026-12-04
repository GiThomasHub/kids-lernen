---
description: Reviewt die noch nicht committeten Änderungen und meldet Risiken. Nutze dies, wenn nach einem Review, einer Beurteilung des Diffs oder einer Einschätzung vor dem Commit gefragt wird.
---

## Aktuelle Änderungen

!`git diff HEAD`

## Auftrag

Beurteile die Änderungen oben. Gib das Ergebnis in drei Abschnitten aus,
jeweils mit `datei:zeile`:

1. **Kritisch** — Fehler, Sicherheitsprobleme, Datenverlust
2. **Warnung** — fehlende Fehlerbehandlung, fehlende Tests, unklare Namen
3. **Idee** — optionale Verbesserungen

Prüfe bei neuen oder geänderten Lektionen zusätzlich:

- Hat `LEKTION.md` **genau eine** Analogie (keine zwei Bilder vermischt)?
- Passt ein neues Demo-Paket unter `pakete/` zum Workspace-Eintrag in der
  Root-`pyproject.toml`?
- Gibt es zu jeder neuen Lektion einen Test unter `tests/`?

Ändere nichts. Ist der Diff leer, sag das in einem Satz.
