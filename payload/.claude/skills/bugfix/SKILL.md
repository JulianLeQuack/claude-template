---
name: bugfix
description: Workflow for bugs from user acceptance tests or production - describe current, expected and unchanged behaviour, reproduce with failing tests, find the root cause, fix, verify, review, open PR, and close spec gaps. Use whenever the user reports a bug, error, screenshot of wrong behaviour or failing scenario.
argument-hint: "<Bugbeschreibung, ggf. Screenshot>"
---

Bug: $ARGUMENTS

1. **Beschreiben**: Nächste freie Nummer aus `specs/bugs/` nehmen und `specs/bugs/BUG-<n>-<kurz>.md` nach `specs/_templates/bug.md` anlegen: Reproduktion, Ist, Soll, Unverändertes Verhalten, betroffene REQ-IDs. Fehlen Informationen für die Reproduktion, frag den Nutzer gezielt. Branch `fix/BUG-<n>-<kurz>`, Commit `docs(bug): BUG-<n> …`.
2. **Reproduzieren** → `test-engineer`, Modus B: fehlschlagender Test für das Soll-Verhalten, grüne Tests für das unveränderte Verhalten. Lässt sich der Bug nicht reproduzieren, beschreibe, was du versucht hast, und frag den Nutzer.
3. **Ursache finden**: Root Cause im Code bestimmen, nicht nur das Symptom; in die Bug-Datei schreiben. Bei schwierigen Ursachen (Nebenläufigkeit, Zustand, unklare Datenlage) über `implementer` mit Modell-Override `opus`.
4. **Spec-Lücke?** Legt die Spec das richtige Verhalten nicht eindeutig fest → `spec-architect` ergänzt das Kriterium (Modus SPEC und KLÄREN) und vermerkt es in der Bug-Datei.
5. **Fix** → `implementer`. Commit `fix(BUG-<n>): …`.
6. **Verifizieren** → `test-engineer`, Modus C, inklusive des ursprünglichen Nutzer-Szenarios und des unveränderten Verhaltens. Dann Bug-Datei auf `Status: fixed`.
7. **Review** → `reviewer`, Modus REVIEW.
8. **PR** mit Template, Titel `fix(BUG-<n>): …`, mit Reproduktionsschritten, Ursache und Testnachweis.
