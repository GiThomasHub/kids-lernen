#!/usr/bin/env bash
# Onboarding-Skript fuer dieses Projekt -- der PRIMAERE Weg, um loszulegen.
#
# Auf einem neuen Rechner:
#   git clone https://github.com/GiThomasHub/kids-lernen.git && cd kids-lernen
#   ./setup.sh
#
# Danach direkt loslegen, nicht ueber dieses Skript:
#   uv run lektionen/01_zahlen_kiste/skripte/schritt3_zaehlen_1_bis_10.py
#   uv run pytest
#
# Idempotent: erneutes Ausfuehren baut nichts neu auf, sondern holt nur
# Aenderungen nach (z. B. eine neue Lektion mit neuem Paket).
set -e

echo "🚀 Starte Projekt-Setup fuer kids-lernen..."

# 0. uv sicherstellen -- bei Bedarf automatisch installieren.
if ! command -v uv >/dev/null 2>&1; then
  echo "📥 uv fehlt -- installiere es..."
  curl -LsSf https://astral.sh/uv/install.sh | sh
  export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
  if ! command -v uv >/dev/null 2>&1; then
    echo "❌ uv-Installation abgeschlossen, aber 'uv' nicht im PATH gefunden."
    echo "   Neue Shell oeffnen (oder PATH neu laden) und ./setup.sh erneut ausfuehren."
    exit 1
  fi
  echo "✅ uv installiert: $(uv --version)"
fi

# 1. Abhaengigkeiten installieren/synchronisieren (inkl. des lokalen
#    Workspace-Pakets pakete/buntstift, das Lektion 1 braucht).
echo "📦 uv sync ..."
uv sync

# 2. pre-commit-Hooks aktivieren, falls vorhanden.
if [ -f ".pre-commit-config.yaml" ]; then
  echo "🪝 Installiere/aktualisiere pre-commit hooks..."
  uv run pre-commit install
fi

echo ""
echo "🎉 Setup abgeschlossen (bzw. auf den neusten Stand gebracht)."
echo "👉 Erste Lektion ausprobieren:"
echo "   uv run lektionen/01_zahlen_kiste/skripte/schritt3_zaehlen_1_bis_10.py"
echo "👉 Alle Tests laufen lassen:"
echo "   uv run pytest"
echo "👉 Mehr zu dieser Lektion (Analogie, Ablauf fuer die Vorfuehrung):"
echo "   lektionen/01_zahlen_kiste/LEKTION.md"
