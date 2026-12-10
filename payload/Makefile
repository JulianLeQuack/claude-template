# Befehlsvertrag des Projekts: Claude, CI und Menschen rufen nur diese Targets auf.
# Beim Einrichten trägt Claude für jedes Target die Befehle des konkreten Stacks ein.
# Ein Target, das noch "todo" aufruft, ist nicht konfiguriert und schlägt absichtlich fehl.
.RECIPEPREFIX = >
.PHONY: setup lint format-check test acceptance build spec-check check

todo = echo "Makefile-Target '$@' ist noch nicht konfiguriert (siehe CLAUDE.md, Abschnitt Befehle)" >&2; exit 1

setup:          ## Abhängigkeiten installieren (reproduzierbar, aus dem Lockfile)
> @$(todo)

lint:           ## statische Analyse inkl. Typprüfung, Warnungen sind Fehler
> @$(todo)

format-check:   ## Formatierung prüfen, ohne zu ändern
> @$(todo)

test:           ## Unit-, Eigenschafts- und Integrationstests, mit Coverage-Grenze
> @$(todo)

acceptance:     ## Akzeptanztests: Nutzerszenarien aus den Specs automatisiert (UI, API oder CLI)
> @$(todo)

build:          ## auslieferbares Artefakt bauen
> @$(todo)

spec-check:     ## Specs gültig, jedes aktive Requirement und jeder behobene Bug hat einen Test
> @python3 scripts/check_specs.py

check: spec-check lint format-check test acceptance build  ## alles, was vor einem PR grün sein muss
