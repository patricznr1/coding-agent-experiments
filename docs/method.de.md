<p align="right"><a href="method.md">English</a> · <b>Deutsch</b></p>

[← Alle Versuche](../README.de.md)

# Wie ich getestet habe

- **Gleiche Bedingungen.** Jeder Aufbau bekam dasselbe Modell, dieselbe Aufgabe und dieselben Grenzen, jedes Mal in einer frischen Umgebung. Das Modell war Claude Opus 5.6, wenn nichts anderes dabeisteht.
- **Verdeckte Tests entscheiden.** Der Agent sieht die Tests nicht, die zählen.
- **Erst der Plan.** Aufgaben, Maße und Lesart des Ergebnisses standen vor dem ersten Lauf fest. Wo ich etwas erst danach angesehen habe, steht es dabei.
- **Blinder Prüfer.** Wo Code benotet wurde, wusste der Prüfer nicht, welcher Aufbau ihn geschrieben hatte. Er ist selbst ein Claude-Modell, deshalb sind die Noten nur ein Nebenmaß.
- **Preise** sind Listenpreise, gerechnet aus den Tokens.

## Die Versuchsaufbauten

| Aufbau | Was dem Agenten mitgegeben wird |
|---|---|
| **Ohne Zusätze** | nichts, nur Claude Code |
| **Regeln** | schriftliche Regeln, Hooks, die Befehle prüfen und sperren, dazu Agenten und Skills |
| **Regeln + Plugins** | dasselbe, dazu Plugins und verbundene Dienste |
| **ECC** | die öffentliche Sammlung [ECC](https://github.com/affaan-m/ECC) 2.2.3 mit ihrem Plugin |

Die Regeln in den Aufbauten „Regeln“ und „Regeln + Plugins“ habe ich selbst zusammengestellt, mein Projekt [RuleBolt](https://github.com/patricznr1/rulebolt) ist aus ihnen hervorgegangen. Ich vergleiche hier also auch eigene Arbeit.
In den beiden großen Vergleichen lief „Regeln“ ohne Plugins, ECC dagegen mit seinem. Über „Regeln + Plugins“ sagen diese beiden Ergebnisse deshalb nichts.

## Was nicht gemessen ist

- **Ob Regeln und Hooks Schaden verhindern.** Gefährliche Befehle aufhalten und Zugangsdaten schützen ist ihr eigentlicher Zweck, und keiner der Vergleiche hat ihn geprüft.
- **Lange Arbeit** über viele Sitzungen, große Projekte, andere Sprachen als Python und die Zusammenarbeit mit einem Menschen.
- **Ob ein Aufbau besser ist, der nur Benutztes lädt.** Das ist der nächste Versuch.
