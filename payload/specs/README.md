# Spec-Format

Eine Datei pro Feature in `specs/features/`, z. B. `specs/features/gebaeudesuche.md`. Die Vorlage ist `specs/_template.md`.

## Regeln
- Jedes Requirement ist eine Überschrift: `### REQ-001: Kurzer Titel`
- IDs sind projektweit eindeutig, laufen hoch und werden **nie** wiederverwendet.
- Direkt unter der Überschrift steht `Status: active`, `Status: deprecated` oder `Status: draft`.
- Optional `Verifikation: manual`, wenn sich ein Requirement nicht automatisiert testen lässt. Das ist dann im PR zu begründen.
- Akzeptanzkriterien als nummerierte Liste im Format **Gegeben / Wenn / Dann**.
- Jedes `active`-Requirement braucht mindestens einen Test, der die ID im Namen trägt. Das prüft `scripts/check_traceability.py` in CI.
- Änderungen und Bugfixes kommen in die Änderungshistorie am Ende der Datei.
