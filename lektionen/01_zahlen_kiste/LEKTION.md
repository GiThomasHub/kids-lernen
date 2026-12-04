# Lektion 1 — Die Zahlen-Kiste

**Thema:** virtuelle Umgebungen & Pakete (warum der Computer manchmal "das
kann ich nicht" sagt, obwohl das Werkzeug doch "irgendwo" existiert)
**Zielgruppe:** ca. 4 Jahre, mit Erwachsenem zusammen
**Technisches Konzept dahinter:** `uv run`, `uv add`/`uv remove`, Projekt-Umgebung
(venv) vs. globale Installation, `ModuleNotFoundError`

## Die Analogie (für dich zum Erzählen)

> Wenn du malen willst, brauchst du eine bestimmte Kiste mit **genau den
> Stiften für dieses Bild**. Jedes Bild hat seine eigene Stiftekiste. Willst
> du mit Buntstiften malen, aber deine Kiste hat gerade keinen Buntstift
> drin — dann kannst du nicht bunt malen, bis du dir einen Buntstift in die
> Kiste legst. Der Computer ist genauso: Jedes Projekt hat seine eigene
> Kiste (das nennt man "virtuelle Umgebung"). Fehlt ihr ein Werkzeug (ein
> "Paket"), sagt der Computer "das hab ich nicht", bis du es mit einem
> Zauberspruch (`uv add buntstift`) in die Kiste legst.

Bewusst **ein** Bild, nicht "Kreide vs. Stift" vermischt mit "Stift fehlt
ganz" — das verwirrt in der Praxis mehr, als es hilft. Hintergrund zur
Korrektur der ursprünglichen Analogie: siehe Chat-Verlauf / `CLAUDE.md`.

## Ablauf für die Vorführung

1. **Ausgangszustand herstellen** (einmalig, vorher, ohne das Kind zuzusehen):
   ```bash
   uv remove buntstift
   ```
2. **Die leere Kiste zeigen:**
   ```bash
   uv run lektionen/01_zahlen_kiste/skripte/schritt1_leere_kiste.py
   ```
   → Meldung "kein Buntstift drin". Frag das Kind: "Was glaubst du, was
   jetzt passieren muss?"
3. **Den Stift dazuholen** — sag den Zauberspruch laut, während du ihn
   eintippst:
   ```bash
   uv add buntstift
   ```
4. **Noch mal nachschauen** (jetzt ist er da):
   ```bash
   uv run lektionen/01_zahlen_kiste/skripte/schritt2_pruefen.py
   ```
5. **Zählen lassen — das grosse Finale:**
   ```bash
   uv run lektionen/01_zahlen_kiste/skripte/schritt3_zaehlen_1_bis_10.py
   ```
6. **Weitermachen, wenn das Kind noch will:**
   ```bash
   uv run lektionen/01_zahlen_kiste/skripte/schritt4_weiterzaehlen.py       # 11-20
   uv run lektionen/01_zahlen_kiste/skripte/schritt4_weiterzaehlen.py 50    # 50-59
   uv run lektionen/01_zahlen_kiste/skripte/schritt5_rueckwaerts.py         # Countdown 10 -> 1
   uv run lektionen/01_zahlen_kiste/skripte/schritt5_rueckwaerts.py 5       # Countdown 5 -> 1
   ```

## Warum das technisch stimmt

- `buntstift` ist ein eigenes, winziges Paket in diesem Repo
  (`pakete/buntstift/`), eingebunden als
  [uv-Workspace-Mitglied](https://docs.astral.sh/uv/concepts/projects/workspaces/).
  Es existiert auf der Festplatte, ist aber **keine Abhängigkeit**, solange
  es nicht in der `pyproject.toml` des Hauptprojekts steht.
- `uv remove buntstift` entfernt genau diesen Eintrag (und damit das Paket
  aus der tatsächlich genutzten `.venv`) — das stellt ehrlich den "Kiste
  ist leer"-Zustand her, keine Simulation.
- `uv add buntstift` findet es über den Workspace, fügt es als Abhängigkeit
  hinzu und installiert es in die `.venv` — danach funktioniert `import
  buntstift` wirklich.
- Nach der Vorführung bleibt `buntstift` normalerweise als Abhängigkeit
  bestehen (damit `uv run pytest` und die CI dieses Repos durchlaufen);
  für eine erneute Vorführung einfach wieder bei Schritt 1 anfangen.

## Mögliche Anschlussfragen eines 4-Jährigen (und Kurzantworten)

- *„Warum hat der Computer den Stift nicht einfach schon?"* — Jede Kiste ist
  nur für ein Projekt. Würde der Computer für jedes Projekt alle Stifte der
  Welt bereithalten, würde seine Kiste riesig und unübersichtlich.
- *„Kann ich den Stift wieder wegnehmen?"* — Ja: `uv remove buntstift`.
- *„Male noch mehr Zahlen!"* — Siehe Schritt 4/5 oben, oder gemeinsam
  `ENDE` in `schritt3_zaehlen_1_bis_10.py` ändern (zeigt: ein Skript ist
  kein Zauberkasten, sondern genau das, was dort steht).
