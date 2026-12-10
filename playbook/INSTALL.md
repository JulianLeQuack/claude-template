# Anleitung für Claude: Projekt aus dem Setup-Repo einrichten

Du liest dieses Setup-Repo nur. Du committest nie hinein und pushst nie dorthin. Gearbeitet wird ausschließlich im Ziel-Repo, das dir der Nutzer genannt hat. Das Ziel-Repo ist ein eigenständiges Projekt und enthält am Ende nichts, was nur zum Einrichten gehört.

## Aufbau des Setup-Repos
- `payload/`: Dateien, die ins Ziel-Repo gehören (Wurzel von `payload/` = Wurzel des Ziel-Repos)
- `playbook/`: Anleitungen für Claude und den Nutzer. **Wird nie ins Ziel-Repo kopiert.**

## Schritte
1. **Parameter** aus der Nachricht des Nutzers: Ziel-Repo, Default-Branch, Stack, Kurzbeschreibung, öffentlich oder privat. Fehlt etwas Wesentliches, frag einmal gesammelt nach.
2. **Ziel-Repo prüfen**: Was existiert schon (CLAUDE.md, specs/, .claude/, .github/, package.json, Tests)? Vorhandene Dateien nie überschreiben, sondern zusammenführen und das im PR erwähnen.
3. **Kopieren**: Alle Dateien aus `payload/` in die Wurzel des Ziel-Repos, Pfade beibehalten. Kopiere nichts aus `playbook/`, und lege weder einen Verweis auf das Setup-Repo noch eine Setup-Doku im Ziel-Repo ab.
4. **Anpassen an den Stack**:
   - `CLAUDE.md`: Platzhalter (`<PROJEKTNAME>`, Stack, Befehle) füllen
   - `package.json`: Skripte `dev`, `lint`, `format:check`, `test`, `test:e2e`, falls sie fehlen, und die Dev-Abhängigkeiten dafür
   - `playwright.config.ts`: Port und Startbefehl des Dev-Servers
   - `.github/workflows/security.yml`: CodeQL-Sprache; `.github/dependabot.yml`: Paketökosystem
   - Bei einem anderen Stack als Node: Befehle, Testdateien und die Dateiendungen in `scripts/check_traceability.py` passend ändern
5. **Erste Spec** aus dem vorhandenen Code und der README ableiten (`specs/features/`): Was die App heute tut, als REQ-IDs mit `Status: active`. Wo Tests fehlen, `Status: draft` und eine Lückenliste. Beispieldateien (`specs/features/example.md`, `tests/e2e/example.spec.ts`) entfernen, sobald echte Specs und Tests existieren.
6. **Prüfen**: `npm ci`, Lint, Tests, `python3 scripts/check_traceability.py`. Ergebnis berichten, nichts beschönigen.
7. **Kontrolle**: `grep -rniE "setup-repo|playbook|payload" .` im Ziel-Repo darf nichts Einrichtungsbezogenes finden.
8. **PR** `chore: Spec-driven Setup` öffnen, nicht mergen.
9. **Manuelle Schritte** für den Nutzer auflisten (Abschnitt "GitHub" in `playbook/GUIDE.md`): Branch Protection, Dependabot, Claude-GitHub-App.
