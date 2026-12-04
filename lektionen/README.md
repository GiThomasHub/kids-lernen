# Lektionen — Übersicht

Jede Lektion ist ein eigener Ordner `NN_name/` mit:

- `LEKTION.md` — Analogie, Ablauf für die Vorführung, technischer Hintergrund
- `skripte/` — die eigentlichen Python-Skripte, `schrittN_<name>.py` benannt,
  ausführbar mit `uv run lektionen/<ordner>/skripte/schrittN_<name>.py`

## Lektionen bisher

| # | Ordner | Thema | Konzept |
|---|---|---|---|
| 1 | [`01_zahlen_kiste`](01_zahlen_kiste/LEKTION.md) | Pakete & virtuelle Umgebungen | `uv add`/`uv remove`, venv |

## Neue Lektion anlegen

Am einfachsten über den Claude-Code-Skill `/neue-lektion` in diesem Repo
(siehe `.claude/skills/neue-lektion/SKILL.md`) — er kopiert `00_vorlage/`,
nummeriert sie passend und trägt sie hier in die Tabelle ein.

Von Hand geht es auch:

1. `00_vorlage/` nach `lektionen/NN_name/` kopieren (`NN` = nächste freie
   zweistellige Nummer).
2. `LEKTION.md` ausfüllen (Analogie **nur ein Bild**, nicht mehrere mischen).
3. Skripte unter `skripte/` nach dem Schema `schrittN_<name>.py` anlegen.
4. Braucht die Lektion ein eigenes Demo-Paket (wie `buntstift` in Lektion 1):
   neuen Ordner unter `pakete/<name>/` anlegen und in der Root-`pyproject.toml`
   unter `[tool.uv.workspace] members` eintragen.
5. Einen Test unter `tests/test_lektion_NN_<name>.py` ergänzen (siehe
   `tests/test_lektion_01_zahlen_kiste.py` als Vorbild).
6. Zeile in der Tabelle oben ergänzen.
