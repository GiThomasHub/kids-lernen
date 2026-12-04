# kids-lernen

Sammlung spielerischer Python-Lektionen, mit denen ein Elternteil einem Kind
(Start ca. 4 Jahre) Grundideen von Programmieren/Technik zeigt. Kein
Softwareprodukt im klassischen Sinn — der "Nutzer" der Skripte ist ein Kind,
Claude bearbeitet/erweitert das Repo im Auftrag des Elternteils.

## Stack & Architektur

- Python 3.13, Paketverwaltung über `uv` (kein pip/requirements.txt).
- `lektionen/NN_name/` ist die Lerneinheit: `LEKTION.md` (Analogie + Ablauf
  für die Vorführung + technischer Hintergrund) plus `skripte/schrittN_*.py`
  (ausführbar mit `uv run`).
- `pakete/<name>/` sind winzige, selbst geschriebene Demo-Pakete, die eine
  einzelne Lektion braucht (z. B. `buntstift` für Lektion 1). Eingebunden
  als `uv`-Workspace-Mitglied (`[tool.uv.workspace]` in der Root-
  `pyproject.toml`), aber **nicht automatisch** eine Abhängigkeit — das ist
  in Lektion 1 Absicht (siehe deren `LEKTION.md`).
- Was man dem Code nicht ansieht: Lektion 1 ist so gebaut, dass `uv remove
  buntstift` den "Paket fehlt"-Zustand *ehrlich* herstellt (nicht simuliert).
  Wer die Vorführung wiederholen will, braucht genau diesen Befehl zuerst.

## Befehle

| Zweck | Befehl |
|---|---|
| Tests | `uv run pytest` |
| Lint | `uv run ruff check .` |
| Format-Check | `uv run ruff format --check .` |
| Alles zusammen (wie Commit und CI) | `pre-commit run --all-files` |
| Eine Lektion ausführen | `uv run lektionen/<ordner>/skripte/schrittN_*.py` |
| Abhängigkeiten ändern | `uv add <paket>` / `uv remove <paket>` (pflegt `uv.lock` automatisch mit) |

## Konventionen

- Skriptdateien: `schrittN_<kurzname>.py`, eine Datei = ein Lerneffekt.
- Jede Lektion hat eine `LEKTION.md` mit **genau einer** Analogie (keine zwei
  Bilder mischen — das verwirrt beim Erklären mehr, als es hilft).
- Skripte sind bewusst einfach: viel `print()`, kurze `time.sleep()`-Pausen
  für Spannung, kein Logging/Abstraktion. Ruff-Regel `S101` (assert) ist für
  `lektionen/**` und `tests/**` deaktiviert, der Rest der Sicherheitsregeln
  (`S`) gilt normal.
- Neue Lektion: Skill `/neue-lektion` nutzen oder `lektionen/README.md`
  Abschnitt "Neue Lektion anlegen" von Hand befolgen.

## Tests

- Ein Test pro Lektion unter `tests/test_lektion_NN_<name>.py`, der die
  Skripte per Subprozess ausführt und die Ausgabe prüft (siehe
  `tests/test_lektion_01_zahlen_kiste.py` als Vorbild).
- Vor jedem Commit `uv run pytest` ausführen.

## Git

- Branches: `feature/<kurz>`, `fix/<kurz>`
- Commits: Conventional Commits (`feat:`, `fix:`, `chore:`, `docs:`)
- Nie direkt auf `main` committen oder pushen
- Nie `git commit --no-verify` — die pre-commit-Hooks sind das lokale
  Sicherheitsnetz, die CI das zentrale
- Abhängigkeiten geändert → `uv.lock` ist bereits mit aktualisiert (das
  macht `uv add`/`uv remove` automatisch) und wird im selben Commit
  eingecheckt

## Sicherheit

- Dieses Projekt hat aktuell keine Secrets/API-Keys — trotzdem: `.env`,
  `*.pem`, `*.key` nie anlegen, lesen oder zitieren (siehe `.gitignore`).
- Keine echten Namen/Fotos von Kindern oder Familienmitgliedern in Code,
  Commits oder Issues.
