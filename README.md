# Setup-Repo: Spec-driven Development mit Claude-Projekten

Dieses Repo ist ein Nachschlagewerk, kein Projekt. Claude liest es beim Einrichten eines neuen Projekts und kopiert nur `payload/` in das neue, eigene Repo. Die neuen Repos haben danach keine Verbindung mehr hierher.

Das Template ist stackunabhängig und für ein Claude-Pro-Abo und GitHub Free ausgelegt. Es legt nur den Prozess fest: Spec als Quelle der Wahrheit, Test vor Code, jede Änderung geprüft durch CI mit Tests, CVE-, Secret- und Code-Scans. Sprache und Werkzeuge trägt Claude beim Einrichten ein.

## So startest du ein neues Projekt

### 1. Vorbereiten (einmalig pro Projekt, ca. 5 Minuten)
1. Auf GitHub ein **leeres Repo** anlegen. Öffentlich empfohlen: Dann sind GitHub Actions, CodeQL und Dependency Review kostenlos.
2. Der **Claude-GitHub-App** Zugriff auf das neue Repo geben: https://github.com/apps/claude
3. Auf [claude.ai/code](https://claude.ai/code) ein **neues Projekt** anlegen. Unter **Context** zwei Repos hinzufügen: das neue Repo und `JulianLeQuack/claude-template`.
4. In **Project settings > General**: Coordinator **Sonnet**, Threads **Sonnet** mit Effort **medium**.

### 2. Erste Nachricht in die Projekt-Unterhaltung
```
Hilf mir beim Bauen von <was du bauen willst, ein Satz>.
Nutze claude-template für die Einrichtung und baue im Repo <github-user>/<neues-repo>.
Starte dafür einen Thread.
```
"Starte dafür einen Thread" nicht weglassen: Nur Threads lesen die Anleitung in diesem Repo.

### 3. Was der Einrichtungs-Thread macht
1. Er stellt dir gesammelt die Fragen aus `playbook/INTAKE.md`: Was, für wen, erste Version, Plattform, Stack, Daten, öffentlich oder privat, Variante voll oder lite. Zu jeder Frage gibt es einen Vorschlag; "passt so" reicht.
2. Er fasst zusammen, was er verstanden hat, und wartet auf dein "ok".
3. Er kopiert `payload/` ins neue Repo, trägt die Befehle für den Stack ein, legt ein minimales Gerüst, die Produkt-Spec und die Feature-Specs der ersten Version an, führt `make check` aus und öffnet einen PR.
4. Er schlägt Projektanweisungen und einen Bauplan vor und listet deine manuellen Schritte auf.

### 4. Abschließen (du)
1. Setup-PR prüfen und **mergen**. Erst danach kennen neue Threads die Agents und Skills.
2. Die vorgeschlagenen Projektanweisungen übernehmen lassen ("Übernimm die Projektanweisungen").
3. In GitHub: Branch Protection mit den Required Checks aus dem Abschlussbericht, "Require actions to be pinned to a full-length commit SHA", Dependabot alerts und security updates.
4. `claude-template` aus dem Projekt-Context entfernen.

### 5. Bauen und weiterentwickeln
- **Erste Version:** "Leg los mit dem Bauplan". Pro Feature startet ein Thread.
- **Neue Anforderung:** in einem Satz in die Projekt-Unterhaltung schreiben, z. B. "Neue Anforderung: Aufgaben bekommen ein Fälligkeitsdatum."
- **Bug aus deinem Test:** Beschreibung und Screenshot posten.
- **Ergebnis:** Pro Änderung ein PR mit Spec-Änderung, Tests und Testnachweis. Du prüfst und mergst.

### Variante voll oder lite
- **voll**: der komplette Prozess unten, für Produkte mit Login, personenbezogenen Daten, mehreren Nutzern oder längerer Pflege.
- **lite**: für Prototypen, Skripte und kleine Tools. Eine `SPEC.md` mit Stichpunkten statt `specs/`, Tests für Logik und Fehlerfälle, Regressionstest bei Bugs, keine REQ-IDs, keine Agents und Skills, CI nur `make check` plus dieselben Security-Scans. Coverage-Grenze, eigenschaftsbasierte Tests und Akzeptanztests nur auf Wunsch.

Bei voll ordnet Claude jede Änderung einer Größe zu: **S** (klein, der Thread arbeitet allein), **M** (neues Feature, zwei Opus-Aufrufe für Spec und Review) oder **L** (Architektur, Daten, Sicherheit: voller Ablauf). Mit "als S" oder "als L" überschreibst du das. Details in `playbook/GUIDE.md`.

## Was in diesem Repo liegt
- `CLAUDE.md`: Einstieg für Claude-Threads, die ein Projekt einrichten
- `playbook/START_PROMPT.md`: Startnachricht und Ablauf (wie oben)
- `playbook/INTAKE.md`: Fragen, die Claude vor dem Einrichten stellt
- `playbook/INSTALL.md`: Anleitung, der Claude beim Einrichten folgt
- `playbook/GUIDE.md`: Einstellungen in GitHub und Claude, Aufwand pro Änderung, Modellwahl
- `playbook/PROJECT_INSTRUCTIONS.md`: Vorlage für die Projektanweisungen
- `playbook/cloud-setup.sh`: optionales Setup-Script für die Cloud-Umgebung
- `payload/`: alles, was ins Projekt-Repo kommt (CLAUDE.md, Verfassung, Spec-Vorlagen, Agents, Skills, Workflows, Prüfskripte)
- `payload-lite/`: Dateien der Variante lite (CLAUDE.md, SPEC.md, Makefile, CI, PR-Vorlage); Security-Workflow, Dependabot und `.gitignore` kommen aus `payload/`

Das Repo muss öffentlich sein, damit Threads es ohne Rechtevergabe lesen können.

## Template verbessern
Änderungen hier per Branch und PR. Bestehende Projekte übernehmen sie nicht automatisch; gib dort einem Thread den Auftrag, eine bestimmte Datei aus `payload/` zu übernehmen.
