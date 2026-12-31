<p align="right"><a href="bug-fixes.md">English</a> · <b>Deutsch</b></p>

[← Alle Versuche](../README.de.md)

# 24 echte Fehlerbehebungen

*Lösen Regeln und Hooks mehr echte Probleme?* Die Aufgaben sind Korrekturen aus bekannten Python-Projekten, übernommen nach dem Wissensstand des Modells.
Der Agent bekam den Text der Fehlermeldung, und die Tests des Projekts entschieden. Ein Lauf je Aufgabe und Aufbau, zusammen 72.

| | Ohne Zusätze | Regeln | ECC |
|---|---:|---:|---:|
| Gelöst | 5 von 24 | 5 von 24 | 5 von 24 |
| Listenpreis, 23 Aufgaben | 23,23 USD | 37,89 USD | 32,28 USD |
| Zeit, 23 Aufgaben | 181 min | 287 min | 197 min |
| Blinder Prüfer, von 15 Punkten | 12,4 | 12,1 | 12,8 |
| Vom Aufbau abgelehnte Aufrufe | 0 | 45 | 33 |

**Ergebnis: kein Unterschied belegt, und der Aufbau mit Regeln kostete 63 % mehr.** Alle drei lösten dieselben fünf Aufgaben. Dass sie gleich gut sind, ist damit nicht bewiesen:
Bei lauter Gleichständen hat der Test nichts zu vergleichen.

**Grenzen.** „Gelöst“ ist streng: Im Mittel bestanden in jedem Aufbau rund 96 % der Tests einer Aufgabe. In mindestens vier Aufgaben verlangen die Tests etwas, das in der Fehlermeldung nicht steht.
Bei Preis und Zeit fehlt eine Aufgabe, an der der Aufbau „Regeln“ die Grenze von 45 Minuten erreichte.

---

Daten: [`bug-fixes.csv`](../data/bug-fixes.csv), nachgerechnet von [`evaluate.py`](../scripts/evaluate.py) · [Wie ich getestet habe und was in den Aufbauten steckt](../docs/method.de.md) · Weiter: [29 Programme: bauen, erweitern, übergeben](programs.de.md)
