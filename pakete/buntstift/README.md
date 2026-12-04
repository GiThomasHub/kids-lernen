# buntstift

Ein absichtlich winziges Übungs-Paket. Es tut nur eine Sache: Zahlen für die
Konsole einfärben. Es existiert nicht, damit jemand es wirklich braucht,
sondern damit **Lektion 1** (`lektionen/01_zahlen_kiste`) echt vorführen kann,
was passiert, wenn ein Paket fehlt — und was passiert, wenn man es mit
`uv add buntstift` dazuholt.

Es ist als [uv-Workspace-Mitglied](https://docs.astral.sh/uv/concepts/projects/workspaces/)
eingebunden (siehe `[tool.uv.workspace]` in der Root-`pyproject.toml`), aber
**keine** Standardabhängigkeit des Hauptprojekts — genau das macht die
Demo in Lektion 1 möglich.
