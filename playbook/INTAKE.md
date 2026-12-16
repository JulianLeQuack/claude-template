# Fragen vor dem Einrichten

Stell die Fragen gesammelt in einer Nachricht, nicht einzeln. Beantwortet der Nutzer etwas schon in seinem Auftrag, frag es nicht noch einmal. Schlag bei jeder Frage eine Standardantwort vor, damit "passt so" eine gültige Antwort ist. Frag höchstens zweimal nach; danach gehst du mit den Standardantworten weiter und kennzeichnest sie im PR als Annahmen.

## Block 1: Produkt (immer)
1. **Was** soll entstehen, in ein bis zwei Sätzen, und welches Problem löst es?
2. **Für wen**: Wer nutzt es (nur du, ein Team, die Öffentlichkeit)?
3. **Erste Version**: Welche drei bis fünf Dinge muss sie können? Was kommt ausdrücklich noch nicht?
4. **Plattform**: Web, Android, iOS, Desktop, Kommandozeile, Bibliothek, API/Backend, Kombination?

## Block 2: Technik (immer, mit Vorschlag)
5. **Stack**: Hast du eine Vorgabe? Sonst schlägst du einen vor, mit einem Satz Begründung und dem wichtigsten Nachteil.
6. **Daten**: Wo liegen die Daten (nur lokal auf dem Gerät, eigener Server, Cloud-Dienst)? Gibt es Konten oder Login?
7. **Externe Dienste oder APIs**, die angebunden werden müssen? Brauchen sie Schlüssel?

## Block 3: Qualität und Ablauf (mit Standardantworten)
8. **Wichtige Qualitätsanforderungen**: z. B. offline nutzbar, Barrierefreiheit, Datenschutz, Ladezeit. Standard: keine besonderen.
9. **Repo**: öffentlich oder privat? Standard: öffentlich (dann sind Actions und CodeQL kostenlos).
10. **Spec-Freigabe**: Soll jeder Thread nach dem Spec-Schritt auf dein "ok" warten? Standard: ja.
11. **Variante**: voll oder lite (Unterschiede in `INSTALL.md`, Abschnitt "Varianten")? Standard aus den Antworten oben: **lite** für Prototypen, Skripte und kleine Tools, die vor allem der Nutzer selbst verwendet; **voll** bei Login oder Rechten, personenbezogenen Daten, mehreren Nutzern oder einem Produkt, das länger gepflegt wird. Schlag eine vor und nenn den Grund in einem Satz.

## Was du dem Nutzer vorher sagst, falls es zutrifft
Prüfe die Antworten gegen `INSTALL.md`, Abschnitt "Grenzen der Cloud-Umgebung". Muss etwas auf seinem Rechner laufen (z. B. iOS-Builds, Android-Emulator, Hardware, GPU), sag ihm das vor dem Einrichten und schlag eine Lösung vor.
