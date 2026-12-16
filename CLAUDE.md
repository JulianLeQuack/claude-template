# Setup-Repo für Spec-driven Development

Dieses Repo ist ein Nachschlagewerk zum Einrichten neuer Projekte. Hier wird nichts gebaut.

## Wann diese Datei gilt
Nur wenn dein Auftrag lautet, ein Projekt einzurichten oder etwas Neues zu bauen und dafür dieses Repo (claude-template) zu nutzen. In jedem anderen Auftrag ignorierst du dieses Repo komplett.

## Was du dann tust
1. Lies `playbook/INSTALL.md` vollständig und folge den Phasen der Reihe nach.
2. Die Fragen an den Nutzer stehen in `playbook/INTAKE.md`. Stell sie, bevor du irgendetwas anlegst.
3. Kopiert wird nur `payload/` ins Ziel-Repo, bei der Variante lite eine Auswahl aus `payload/` plus `payload-lite/` (siehe `playbook/INSTALL.md`). Alles in `playbook/` bleibt hier.

## Was du nie tust (beim Einrichten eines Projekts)
- In dieses Repo committen oder pushen. Ausnahme: Der Nutzer beauftragt dich ausdrücklich, das Template selbst zu ändern; dann nur per Branch und PR.
- Code für das Produkt in diesem Repo anlegen
- Im Ziel-Repo auf dieses Repo verweisen
