<p align="right"><a href="security-step.md">English</a> · <b>Deutsch</b></p>

[← Alle Versuche](../README.de.md)

# Macht ein Sicherheitsschritt den Code sicherer?

*Schreibt Claude Code öfter sicheren Code, wenn es vorher überlegt, was nie passieren darf, und das mit eigenen Angriffen testet?* Die 20 Aufgaben stammen aus [SusVibes](https://github.com/LeiLiLab/susvibes) ([Studie](https://arxiv.org/abs/2512.03262)).
Bei jeder brachte eine echte Funktion in einem echten Projekt einmal eine Sicherheitslücke mit. Der Schritt besteht aus einer Anweisung und einer Prüfung am Ende. Er verlangt Pflichten, die im Projekt belegt sind, je einen Angriffstest dazu und den Nachweis, dass dieser Test ohne den Schutz fällt.
Je Aufgabe und Aufbau gab es einen Lauf.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../charts/security-de-dark.svg">
  <img alt="Die 20 Aufgaben einzeln. Ohne Zusätze bestehen 8 Lösungen Funktions- und Sicherheitstests, mit Sicherheitsschritt 13." src="../charts/security-de-light.svg">
</picture>

| | Ohne Zusätze | Mit Sicherheitsschritt |
|---|---:|---:|
| Funktionstests bestanden | 20 von 20 | 20 von 20 |
| Funktions- und Sicherheitstests bestanden | 8 von 20 | **13 von 20** |
| Listenpreis | 17,58 USD | 24,34 USD |
| Zeit | 97 min | 154 min |

**Ergebnis: ein gutes Zeichen, noch kein Beweis.** Der Schritt gewann fünf Aufgaben und verlor keine, und er kostete 38 % mehr. Alle Lösungen erfüllten ihre Funktion. Bei so wenigen Aufgaben kann ein solcher Abstand noch Zufall sein (p = 0,06).
Deshalb bereite ich eine größere Prüfung mit 80 neuen Aufgaben und unverändertem Schritt vor.

**Grenzen.** Nur Python, eine Aufgabe je Projekt. Der Versuch zeigt nicht, welcher Teil des Schritts wirkt: Die Prüfung am Ende schickte keine Lösung zurück. Sieben Aufgaben verfehlten beide. Bei fünf davon ist die Wertung strittig, weil der Test zum Beispiel etwas verlangt, das die Beschreibung nicht nennt.
Das habe ich erst nach dem Ergebnis nachgelesen, an der Wertung ändert es nichts.

---

Daten: [`security-step.csv`](../data/security-step.csv), nachgerechnet von [`evaluate.py`](../scripts/evaluate.py) · [Wie ich getestet habe und was in den Aufbauten steckt](../docs/method.de.md) · Weiter: [Was geht durch eine Änderung noch kaputt?](what-changes-break.de.md)
