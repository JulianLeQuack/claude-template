---
name: bugfix
description: Workflow for bugs from user acceptance tests or production. Use whenever the user reports a bug, error, screenshot of wrong behaviour or failing scenario.
argument-hint: "<Bugbeschreibung, ggf. Screenshot> [als S|M|L]"
---

Bug: $ARGUMENTS

Größe und Regeln aus CLAUDE.md, meist S.
1. `specs/bugs/BUG-<n>-<kurz>.md` nach `specs/_templates/bug.md`, Branch `fix/BUG-<n>-<kurz>`. Nachfragen, falls nicht reproduzierbar beschrieben.
2. Roter Test `BUG-<n>: …` für das Soll, grüne Tests für unverändertes Verhalten. Nicht reproduzierbar: fragen.
3. Root Cause in die Bug-Datei. Nach zwei erfolglosen Anläufen: Nutzer fragen.
4. Spec-Lücke in `spec.md` schließen. Kleinster Fix, betroffene Tests, einmal `make check`, `Status: fixed`.
5. Selbstprüfung (L: `reviewer`, Modus REVIEW), PR `fix(BUG-<n>): …` mit Ursache, Größe, Testnachweis.
