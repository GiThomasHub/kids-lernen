# kids-lernen

Spielerische, schritt-für-schritt-Lektionen, um einem Kind (hier: Start bei
ca. 4 Jahren) Grundideen von Programmieren und Technik zu zeigen — mit echten,
winzigen Python-Skripten statt nur Bildern. Für Papa/Mama zum Vorbereiten und
Vorführen, nicht für das Kind zum Selber-Lesen.

**Wichtig:** Jede Lektion ist bewusst klein, eigenständig und erweiterbar.
Das Repo ist der Startpunkt — es soll mit der Zeit wachsen.

## Loslegen

```bash
git clone https://github.com/GiThomasHub/kids-lernen.git
cd kids-lernen
./setup.sh
```

Danach direkt die erste Lektion ausprobieren:

```bash
uv run lektionen/01_zahlen_kiste/skripte/schritt3_zaehlen_1_bis_10.py
```

Der genaue Ablauf für die Vorführung (inkl. was du *vorher* sagst und was du
*live* eintippst) steht in [`lektionen/01_zahlen_kiste/LEKTION.md`](lektionen/01_zahlen_kiste/LEKTION.md).

## Struktur

```
kids-lernen/
├── lektionen/              # der eigentliche Inhalt -- eine Lektion pro Ordner
│   ├── 00_vorlage/         # Kopiervorlage für neue Lektionen
│   └── 01_zahlen_kiste/    # Lektion 1: Pakete/venv -> 1-10 zählen
├── pakete/                 # winzige Demo-Pakete, die einzelne Lektionen brauchen
│   └── buntstift/          # z. B. für Lektion 1
├── tests/                  # ein Test pro Lektion
├── .claude/                # Claude-Code-Setup dieses Repos (Skills, Agent, Hooks)
└── setup.sh                # einziger Befehl für einen frischen Klon
```

## Lektionen

Siehe [`lektionen/README.md`](lektionen/README.md) für die Übersicht und wie
eine neue Lektion dazukommt.

## Für Claude Code

Dieses Repo hat ein eigenes `.claude/`-Setup:

- Skills: `/review`, `/test-all`, `/neue-lektion` (scaffoldet eine neue Lektion
  aus der Vorlage)
- Subagent: `code-reviewer`
- Details und Konventionen: [`CLAUDE.md`](CLAUDE.md)

## Qualität

```bash
uv run pytest              # Tests
uv run ruff check .        # Linter
uv run ruff format --check .  # Formatierung
pre-commit run --all-files    # alles zusammen, wie beim Commit/in der CI
```
