# Anleitung für Claude: Projekt aus dem Setup-Repo einrichten

Du liest dieses Setup-Repo nur. Du committest nie hinein und pushst nie dorthin. Gearbeitet wird ausschließlich im Ziel-Repo, das dir der Nutzer genannt hat. Das Ziel-Repo ist ein eigenständiges Projekt und enthält am Ende nichts, was nur zum Einrichten gehört.

## Grundidee
`payload/` ist stackunabhängig. Es legt den Prozess fest (Spec → Tests → Implementierung → Verifikation → Review → PR → CI mit Tests, CVE- und Code-Scans), aber keine Sprache und kein Framework. Der Stack kommt an genau vier markierten Stellen hinein:

| Stelle | Was du einträgst |
|---|---|
| `Makefile`, Targets `setup` `lint` `format-check` `test` `acceptance` `build` | die Befehle des Stacks |
| `.github/workflows/ci.yml`, Block `TOOLCHAIN` | Setup-Actions für den Stack, z. B. `actions/setup-java` |
| `.github/workflows/security.yml`, Block `CODEQL` | CodeQL-Sprache(n), ggf. `build-mode` |
| `.github/dependabot.yml`, Block `ECOSYSTEMS` | ein Eintrag pro Paketmanager |

Dazu kommen die Platzhalter in `CLAUDE.md` (Projektname, Stack, wie Akzeptanztests laufen). Alles andere übernimmst du unverändert.

## Aufbau des Setup-Repos
- `payload/`: Dateien, die ins Ziel-Repo gehören (Wurzel von `payload/` = Wurzel des Ziel-Repos)
- `playbook/`: Anleitungen für Claude und den Nutzer. **Wird nie ins Ziel-Repo kopiert.**

## Schritte
1. **Parameter** aus der Nachricht des Nutzers: Ziel-Repo, Default-Branch, öffentlich oder privat, Produktbeschreibung, Stack (falls genannt). Ist kein Stack genannt, schlag einen passenden vor und warte auf Bestätigung, bevor du Schritt 4 machst.
2. **Ziel-Repo prüfen**: Was existiert schon (Code, CLAUDE.md, specs/, .claude/, .github/, Build-Dateien, Tests)? Vorhandene Dateien nie überschreiben, sondern zusammenführen und das im PR erwähnen. Ein bestehender Stack hat Vorrang vor jedem Vorschlag.
3. **Kopieren**: Alle Dateien aus `payload/` in die Wurzel des Ziel-Repos, Pfade beibehalten. Kopiere nichts aus `playbook/`, und lege weder einen Verweis auf das Setup-Repo noch eine Setup-Doku im Ziel-Repo ab.
4. **Stack eintragen** an den vier Stellen oben und in `CLAUDE.md`:
   - Jedes Make-Target muss wirklich etwas prüfen. Ein Target nie mit `true` oder `exit 0` überbrücken.
   - `acceptance`: die Nutzerszenarien automatisiert so nah am echten Einsatz, wie es in einer Linux-VM ohne GPU geht, z. B. Browser-Automatisierung für Web, API-Aufrufe für Services, CLI-Aufrufe für Tools, Instrumented- oder Robolectric-Tests für Android. Was dort nicht automatisierbar ist, beschreibst du in `CLAUDE.md` unter "Wie Akzeptanztests laufen" und markierst die Requirements später mit `Verifikation: manual`.
   - Leeres Repo ohne Code: Lege nur ein minimales Gerüst an, mit dem jedes Make-Target einmal grün läuft (Lint-Konfiguration, ein Test, ein Build). Keine Features.
   - Findet `scripts/check_traceability.py` die Tests des Stacks nicht über die Namenserkennung, stell das Target `traceability` im Makefile auf `--tests <verzeichnisse>` um.
5. **Specs**: Gibt es schon Code, leite eine erste Spec in `specs/features/` ab (REQ-IDs mit `Status: active`, wo Tests existieren, sonst `Status: draft` mit Lückenliste). Ohne Code bleibt nur `specs/features/example.md` stehen. Die Datei löschst du, sobald die erste echte Spec da ist.
6. **Prüfen**: `make setup` und `make check` ausführen. Ergebnis ehrlich berichten. Jeder `TODO`-Rest und jedes noch nicht konfigurierte Target ist ein Fehler: `grep -rn "TODO-set-during-setup\|noch nicht konfiguriert" .` darf außerhalb der Definition von `todo` im Makefile nichts finden.
7. **Kontrolle**: `grep -rniE "setup-repo|playbook|payload" .` im Ziel-Repo darf nichts Einrichtungsbezogenes finden.
8. **PR** `chore: Spec-driven Setup` öffnen, nicht mergen. In der Beschreibung: gewählter Stack, eingetragene Befehle, Ergebnis von `make check`, was nicht automatisiert prüfbar ist.
9. **Manuelle Schritte** für den Nutzer auflisten (Abschnitt "GitHub" in `playbook/GUIDE.md`).
