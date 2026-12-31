<p align="right"><a href="README.md">English</a> · <b>Deutsch</b></p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="charts/banner-de-dark.svg">
  <img alt="Was hilft einem Coding-Agenten wirklich? Gemessene Versuche mit Claude Code." src="charts/banner-de-light.svg">
</picture>

<p align="center">
  <a href="https://github.com/patricznr1/coding-agent-experiments/actions/workflows/check.yml"><img alt="Check" src="https://github.com/patricznr1/coding-agent-experiments/actions/workflows/check.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT-Lizenz" src="https://img.shields.io/badge/license-MIT-B27A12"></a>
  <img alt="Claude Code" src="https://img.shields.io/badge/agent-Claude%20Code-39424F">
  <a href="data"><img alt="Open data" src="https://img.shields.io/badge/data-CSV-39424F"></a>
</p>

Regeln, Hooks, Plugins, Prüfwerkzeuge: Einem Coding-Agenten kann man viel mitgeben. Was davon wirkt, und was kostet es?
Dafür habe ich eine Versuchsreihe mit [Claude Code](https://code.claude.com/docs/en/overview) entworfen und durchgeführt.
Aufgaben und Auswertung standen vor jedem Vergleich fest, und auch Ergebnisse ohne messbaren Unterschied stehen hier.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="charts/results-de-dark.svg">
  <img alt="6 von 6 Läufen vermieden mit einer Regel den Fehler, ohne sie 0 von 6. 8 von 9 alten Folgeschäden meldete der Vergleich vor und nach der Änderung, die vorhandenen Tests allein 2 von 9. 49 von 80 Lösungen waren mit Sicherheitsschritt sicher, ohne ihn 38 von 80, bei 58 % höherem Preis. Ein ganzer Aufbau kostet das 1,4- bis 3-Fache und löste nicht mehr Aufgaben." src="charts/results-de-light.svg">
</picture>

**Kurz gesagt:** Funktionierenden Code schreibt das Modell schon von allein. Ganze Aufbauten machten ihn nicht richtiger, manche aber aufgeräumter oder besser getestet, und alle kosteten mehr.
Sicher war der Code ohne Hilfe in weniger als der Hälfte der geprüften Aufgaben, die alle eine Sicherheitslücke nahelegen.
Gelohnt hat sich, genau dort etwas zu ergänzen, wo das Modell ohne Hilfe danebenliegt.

## Alle Versuche

### Was geholfen hat

| Versuch | Ergebnis | Was ich daraus mache |
|---|---|---|
| **[Eine Regel gegen einen Fehler, den das Modell wirklich macht](experiments/single-rule.de.md)**<br><sub>12 Läufe an der entscheidenden Aufgabe</sub> | In 6 von 6 Läufen vermieden, ohne Regel in 0 von 6. Wo das Modell es ohnehin richtig macht, kein Nutzen belegt. | Keine Regel ohne Fall, der scheitert |
| **[Ein Sicherheitsschritt mit Angriffstests](experiments/security-step.de.md)**<br><sub>80 Aufgaben, 160 Läufe</sub> | 49 statt 38 von 80 Lösungen sicher, 58 % teurer | Nutzen, wo Code fremde Eingaben verarbeitet |
| **[Nach einer Änderung prüfen, was davon abhängt](experiments/what-changes-break.de.md)**<br><sub>9 alte Schäden, 24 gewöhnliche Änderungen</sub> | 8 von 9 Schäden gemeldet, 3 von 24 gewöhnlichen Änderungen ohne Grund gesperrt | Wird Teil des Ablaufs |
| **[Denselben Fehler anderswo suchen](experiments/what-changes-break.de.md)**<br><sub>10 Korrekturen</sub> | In 9 von 10 Fällen gefunden, rund 1 USD je Suche | Im Alltag weiter messen |
| **[Zwei Aufrufe zugleich und Abstürze durchspielen](experiments/concurrency-and-crashes.de.md)**<br><sub>1 Anwendung, 320 Reihenfolgen, 66 Abstürze</sub> | Den bekannten Fehler gefunden, nach der Korrektur still | Bei Code nutzen, der in Datenbanken schreibt |
| **[Mehr zufällige Testfälle](experiments/smaller-experiments.de.md)**<br><sub>7 eingebaute Fehler</sub> | 5.000 statt 100 fanden jeden eingebauten Fehler | Bei Funktionen nutzen, die rechnen |

### Was ganze Aufbauten verändern

| Versuch | Ergebnis | Was ich daraus mache |
|---|---|---|
| **[29 Programme: bauen, erweitern, übergeben](experiments/programs.de.md)**<br><sub>261 Läufe</sub> | ECC schrieb aufgeräumteren Code mit viel mehr Tests, zum 2,4-fachen Preis | Sinnvoll, wenn der Code lange leben soll |
| **[24 echte Fehlerbehebungen](experiments/bug-fixes.de.md)**<br><sub>72 Läufe</sub> | Alle Aufbauten lösten dieselben 5, mit Regeln 63 % teurer | Nicht für kleine, klare Korrekturen |
| **[Regeln und Plugins zusammen](experiments/rules-and-plugins.de.md)**<br><sub>2 kleine Programme, 1 bestehendes Projekt</sub> | Alle verdeckten Tests bestanden, wie auch ohne, zum 2,3- bis 3-fachen Preis | Nur laden, was benutzt wird |
| **[Voll, schlank oder gar nichts](experiments/full-slim-plain.de.md)**<br><sub>7 Läufe</sub> | Mit Regeln + Plugins bekam die App in 3 von 3 Läufen einen Schutz, den niemand verlangt hatte | Den Sicherheitsteil behalten |
| **[Code aus echten Projekten](experiments/real-projects.de.md)**<br><sub>8 Projekte neben 11 bekannten</sub> | Mit Regeln + Plugins gebaut: bei den gezeigten Maßen gleichauf mit den bekannten oder davor | Struktur und Tests weiter messen |

### Was ich über Wächter und Werkzeuge gelernt habe

| Versuch | Ergebnis | Was ich daraus mache |
|---|---|---|
| **[Alles stoppen, was riskant aussieht](experiments/false-alarms.de.md)**<br><sub>1.072 Stopps</sub> | 43 bis 49 % der Stopps waren unnötig | Drei Antworten: stoppen, fragen, warnen |
| **[Sperrmuster und Hooks in Claude Code](experiments/deny-patterns.de.md)**<br><sub>19 Fälle, wiederholbar</sub> | `rm -fr` kommt an einer Regel für `rm -rf` vorbei | Befehle zerlegen, bei Ausfall sperren |
| **[Andere Schreibweisen für dieselbe Regel sammeln](experiments/deny-patterns.de.md#wie-viele-schreibweisen-fängt-eine-regel)**<br><sub>407 Schreibweisen, 18 Regeln</sub> | 229 statt 168 gestoppt, kein neuer Fehlalarm an 106 beurteilten Stopps | Jede Regel mit Ausweichformen testen |
| **[Ein Aufrufgraph für übersehene Stellen](experiments/what-changes-break.de.md)**<br><sub>11 Korrekturen</sub> | Nannte 2 von 11 | Dafür nicht übernommen |
| **[Ein zusätzliches Prüfwerkzeug](experiments/smaller-experiments.de.md)**<br><sub>8 Pull Requests, 15 bekannte Fehler</sub> | Fand nicht mehr Fehler als dasselbe Modell ohne das Werkzeug | Nicht übernommen |

## Die Kosten im Vergleich

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="charts/price-de-dark.svg">
  <img alt="Was die Zusätze kosten, Listenpreis im Vergleich zu Claude Code ohne Zusätze. 24 Fehlerbehebungen: Regeln 1,6-fach, ECC 1,4-fach. 29 Programme: 2,9- und 2,4-fach. Zwei kleine Programme: Regeln + Plugins 3,0-fach, ECC 2,5-fach. Bestehendes Projekt: 2,3- und 1,4-fach." src="charts/price-de-light.svg">
</picture>

## Wie ich getestet habe

Jeder Aufbau bekam dasselbe Modell, dieselbe Aufgabe und dieselben Grenzen, in einer frischen Umgebung. Verdeckte Tests entscheiden, und jede Seite nennt die Grenzen ihres Versuchs.
Einige Aufbauten sind meine eigene Arbeit, das steht jeweils dabei. [Methode, Aufbauten und was nicht gemessen ist](docs/method.de.md)

## Selbst nachprüfen

```bash
git clone https://github.com/patricznr1/coding-agent-experiments
cd coding-agent-experiments
python scripts/evaluate.py     # rechnet drei Versuche aus den Daten nach
python scripts/guards.py       # wiederholt die Sperrmuster, braucht Claude Code
```

Pakete oder ein Konto brauchst du dafür nicht. Die [Daten](data) decken die Fehlerbehebungen, die Programme und den Sicherheitsschritt ab. Die übrigen Versuche enthalten privaten Code oder Protokolle und stehen deshalb ohne Rohdaten hier.

## Was als Nächstes kommt

- Ein Aufbau, der nur lädt, was benutzt wird

Neue Ergebnisse kommen laufend dazu, die [Änderungen](CHANGELOG.md) stehen auf Englisch.
Einen Fehler gefunden oder etwas anderes gemessen? [Schreib ein Issue](https://github.com/patricznr1/coding-agent-experiments/issues/new/choose).

## Lizenz

[MIT](LICENSE). Zum Zitieren gibt es oben rechts auf der Seite „Cite this repository“.
