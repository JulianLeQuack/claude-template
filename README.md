# Setup-Repo: Spec-driven Development mit Claude-Projekten

Dieses Repo ist ein Nachschlagewerk, kein Projekt. Claude liest es beim Einrichten eines neuen Projekts und kopiert nur `payload/` ins neue, eigene Repo. Die neuen Repos haben keine Verbindung hierher.

Das Template ist stackunabhängig. Es legt nur den Prozess fest: Spec als Quelle der Wahrheit, Tests vor Code, Rückverfolgbarkeit Requirement → Test, Review gegen die Spec, CI mit Tests, CVE-Scans (OSV-Scanner, Dependency Review, Dependabot) und Code-Scans (CodeQL). Sprache und Werkzeuge trägt Claude beim Einrichten über das `Makefile` und drei markierte Blöcke in `.github/` ein.

- `playbook/START_PROMPT.md`: Prompt für den Start eines neuen Projekts
- `playbook/INSTALL.md`: Anleitung, der Claude folgt
- `playbook/GUIDE.md`: Einrichtung in GitHub und claude.ai, Modellwahl
- `playbook/PROJECT_INSTRUCTIONS.md`: Text für die Projekteinstellungen
- `playbook/cloud-setup.sh`: optionales Setup-Script für die Cloud-Umgebung
- `payload/`: alles, was ins Projekt-Repo gehört (CLAUDE.md, Specs, Agents, Skills, Workflows, Skripte)

Das Repo sollte öffentlich sein, damit Threads es ohne Rechtevergabe klonen können.
