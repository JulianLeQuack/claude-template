# Befehlsvertrag des Projekts: Claude, CI und Menschen rufen nur diese Targets auf.
# Beim Einrichten trägt Claude für jedes Target die Befehle des konkreten Stacks ein.
# Ein Target, das noch "todo" aufruft, ist nicht konfiguriert und schlägt absichtlich fehl.
.RECIPEPREFIX = >
.PHONY: setup lint format-check test acceptance build traceability check

todo = echo "Makefile-Target '$@' ist noch nicht konfiguriert (siehe CLAUDE.md, Abschnitt Befehle)" >&2; exit 1

setup:          ## Abhängigkeiten installieren
> @$(todo)

lint:           ## statische Analyse
> @$(todo)

format-check:   ## Formatierung prüfen, ohne zu ändern
> @$(todo)

test:           ## Unit- und Integrationstests
> @$(todo)

acceptance:     ## Akzeptanztests: Nutzerszenarien aus den Specs automatisiert (UI, API oder CLI)
> @$(todo)

build:          ## auslieferbares Artefakt bauen
> @$(todo)

traceability:   ## jedes aktive Requirement hat einen Test
> @python3 scripts/check_traceability.py

check: lint format-check test acceptance traceability  ## alles, was vor einem PR grün sein muss
