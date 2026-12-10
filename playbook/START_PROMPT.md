# Ein neues Projekt starten

## Vorbereitung (einmal pro Projekt)
1. Auf GitHub ein leeres Repo anlegen und die Claude-GitHub-App dafür freigeben: https://github.com/apps/claude
2. Auf claude.ai/code ein neues Projekt anlegen. Unter Context das neue Repo **und** `JulianLeQuack/claude-template` hinzufügen.

## Erste Nachricht in die Projekt-Unterhaltung

```
Hilf mir beim Bauen von <was du bauen willst, ein Satz>.
Nutze claude-template für die Einrichtung und baue im Repo <github-user>/<neues-repo>.
Starte dafür einen Thread.
```

Der Satz "Starte dafür einen Thread" ist wichtig: Die Anleitung im Setup-Repo lesen nur Threads, nicht die Projekt-Unterhaltung selbst.

## Was danach passiert
1. Der Thread stellt dir die Fragen aus `playbook/INTAKE.md` (Produkt, erste Version, Plattform, Stack, Daten, Repo-Sichtbarkeit, Spec-Freigabe) und fasst zusammen, was er verstanden hat.
2. Nach deinem "ok" richtet er das Ziel-Repo ein, legt die Produkt-Spec und die Feature-Specs der ersten Version an und öffnet einen PR.
3. Du mergst den PR. Erst danach kennen neue Threads die Agents und Skills.
4. Claude übernimmt die Projektanweisungen und den Bauplan. Mit "Leg los mit dem Bauplan" startet für jedes Feature ein Thread mit `/new-requirement`.
5. Du erledigst die manuellen Schritte aus dem Abschlussbericht und entfernst claude-template aus dem Projekt-Context.
