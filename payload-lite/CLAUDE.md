# <PROJEKTNAME>

<Ein Absatz: Was das Produkt tut und für wen. Details in SPEC.md.>

## Stack
<Beim Einrichten ausfüllen: Sprache, Frameworks, Zielplattform, Testwerkzeuge.>

## Befehle
Nur über `make`: `setup`, `lint`, `format-check`, `test`, `build`. Vor jedem PR `make check` (alles, Ausgabe nur bei Fehlern).

## Ablauf
SPEC.md → Code mit Tests → `make check` → PR. Nie in den Default-Branch pushen, nie mergen.
- Verhalten steht als Stichpunkte in `SPEC.md`. Ändert sich Verhalten, im selben PR `SPEC.md` anpassen. Reine Refactorings, Abhängigkeiten und Tooling brauchen keine Spec-Änderung.
- Neue Logik bekommt Tests, Fehlerfälle eingeschlossen, wo es Eingaben gibt. Reine Oberfläche und Texte brauchen keine Tests.
- Bug: zuerst ein Regressionstest, der aus dem richtigen Grund fehlschlägt, dann der kleinste Fix. Der Testname beschreibt den Bug (oder nennt die Issue-Nummer).
- Unklar: fragen, nicht raten. Bei kleinen Entscheidungen die einfachste Variante wählen und im PR nennen.

## Regeln
- Einfachste Lösung, nichts Spekulatives. Neue Abhängigkeit im PR in einem Satz begründen.
- Eingaben validieren, keine Secrets im Repo, keine verschluckten Fehler.
- Tests, Checks und CI nie abschwächen, um etwas grün zu bekommen. Wenn eine Prüfung im Weg steht: Nutzer fragen.
- CI-Fehler: ein Versuch, dann Nutzer fragen.

## Kontext sparen
- Erst grep, dann nur die relevanten Zeilen lesen. Dateien nicht erneut lesen.
- Befehle mit langer Ausgabe in eine Logdatei umleiten und nur Fehler lesen. `git diff --stat` vor `git diff`.
