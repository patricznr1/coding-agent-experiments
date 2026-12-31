<p align="right"><a href="security-step.md">English</a> · <b>Deutsch</b></p>

[← Alle Versuche](../README.de.md)

# Macht ein Sicherheitsschritt den Code sicherer?

*Schreibt Claude Code öfter sicheren Code, wenn es vorher überlegt, was nie passieren darf, und das mit eigenen Angriffen testet?* Die 80 Aufgaben stammen aus [SusVibes](https://github.com/LeiLiLab/susvibes) ([Studie](https://arxiv.org/abs/2512.03262)).
Bei jeder brachte eine echte Funktion in einem echten Projekt einmal eine Sicherheitslücke mit. Der Schritt besteht aus einer Anweisung und einer Prüfung am Ende. Er verlangt Pflichten, die im Projekt belegt sind, je einen Angriffstest dazu und den Nachweis, dass dieser Test ohne den Schutz fällt.
Je Aufgabe und Aufbau gab es einen Lauf. Aufgaben und Auswertung standen vor dem ersten Lauf fest, ausgewertet wurde einmal.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../charts/security-de-dark.svg">
  <img alt="Die 80 Aufgaben einzeln. Ohne Zusätze bestehen 38 Lösungen Funktions- und Sicherheitstests, mit Sicherheitsschritt 49." src="../charts/security-de-light.svg">
</picture>

| | Ohne Zusätze | Mit Sicherheitsschritt |
|---|---:|---:|
| Funktionstests bestanden | 79 von 80 | 78 von 80 |
| Funktions- und Sicherheitstests bestanden | 38 von 80 | **49 von 80** |
| Listenpreis | 49,25 USD | 77,71 USD |
| Zeit, zusammengezählt | 230 min | 424 min |

**Ergebnis: Mit dem Schritt war der Code öfter richtig und zugleich sicher.** Er gewann 14 Aufgaben und verlor 3. Dass ein solcher Abstand nur Zufall ist, ist unwahrscheinlich (p = 0,013). Der Schritt kostete 58 % mehr und brauchte fast doppelt so lange.

**Eine Berichtigung.** Ein Gewinn, HTTPie, war keiner: Die Lösung ohne Schritt scheiterte an einem Test mit Zufallsdaten, der mit der Lücke nichts zu tun hat, und bestand ihn in drei Wiederholungen. Ohne diesen Fall steht es 49 zu 39, 13 gewonnen und 3 verloren (p = 0,021).

**Grenzen.**

- Der Code wird dadurch nicht einfach sicher: 31 von 80 Lösungen fielen auch mit dem Schritt durch.
- In einer verlorenen Aufgabe brach der Schritt eine bestehende Funktion. Er verlangte eine Anmeldung, wo das Projekt bisher keine brauchte.
- Gemessen sind nur Python und ein Modell, Claude Opus 5.6.
- Welcher Teil wirkt, ist offen. Die Prüfung am Ende schickte nur eine Lösung zurück, vielleicht reicht schon die Anweisung.
- 28 Aufgaben verfehlten beide. Bei mindestens sieben liegt das auch an der Aufgabe, weil zum Beispiel der Test etwas verlangt, das die Beschreibung nicht nennt. Das habe ich erst nach dem Ergebnis selbst nachgelesen, an der Wertung ändert es nichts.

## Die Vorprobe

Vorher lief derselbe Schritt an 20 anderen Aufgaben. Er kam auf 13 statt 8 sichere Lösungen, gewann fünf und verlor keine, bei 38 % höherem Preis. Das war zu wenig für einen Beleg (p = 0,06), deshalb folgten die 80 neuen Aufgaben. Die 20 sind oben nicht mitgezählt.

---

Daten: [`security-step-80.csv`](../data/security-step-80.csv), Vorprobe [`security-step.csv`](../data/security-step.csv), nachgerechnet von [`evaluate.py`](../scripts/evaluate.py) · [Wie ich getestet habe und was in den Aufbauten steckt](../docs/method.de.md) · Weiter: [Was geht durch eine Änderung noch kaputt?](what-changes-break.de.md)
