<p align="right"><a href="smaller-experiments.md">English</a> · <b>Deutsch</b></p>

[← Alle Versuche](../README.de.md)

# Kleinere Versuche

| Frage | Ergebnis | Grenzen |
|---|---|---|
| **Findet [Open Code Review](https://github.com/alibaba/open-code-review) mehr Fehler?** 8 Pull Requests mit 15 bekannten Fehlern | 7 gefunden und 2 teilweise, dasselbe Modell ohne das Werkzeug 9. Sechs Fehler übersahen beide. 14 % mehr Tokens. | Je ein Lauf. Der eigene Prüfagent des Werkzeugs lief nicht, nur der Modus, der die Prüfung an Claude abgibt. |
| **Wie viele Zufallsfälle braucht ein Eigenschaftstest?** 7 eingebaute Fehler, Hypothesis | 100 Fälle: 12 von 21 Läufen fanden den Fehler. 5.000 Fälle: 7 von 7, in unter einer Sekunde. | Kurze Eingaben, die es dem Zufall leichter machen. |
| **Finden CrossHair und Nagini mehr?** Sie suchen oder beweisen Fehler rechnerisch | CrossHair fand 5 der 7. Es fand auch zwei echte Fehler im geprüften Code, Hypothesis allein aber ebenso. Nagini bewies einen nachgebauten Kern, kann aber keinen Code lesen, der Text zeichenweise durchgeht. | 30 Sekunden Rechenzeit je Fall. |
| **Lässt sich vorhersagen, was eine Aufgabe kostet?** 6 Arbeitspakete, ein Schätzskript | Weit daneben: Der echte Preis lag bei 4 % der Schätzung (Median), die Arbeitszeit bei 55 %. Alle 153 Abnahmetests bestanden im ersten Anlauf. | Ein Paket hat keinen Preis und zählt nicht mit. |

---

[Wie ich getestet habe und was in den Aufbauten steckt](../docs/method.de.md)
