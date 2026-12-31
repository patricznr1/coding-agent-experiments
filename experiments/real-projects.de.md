<p align="right"><a href="real-projects.md">English</a> · <b>Deutsch</b></p>

[← Alle Versuche](../README.de.md)

# Wie sieht Code aus echten Projekten aus?

Die Versuche oben laufen an ausgesuchten Aufgaben. Dazu habe ich Code aus der Praxis gemessen: 8 meiner Python-Projekte, seit August mit Regeln + Plugins gebaut, neben 11 bekannten,
darunter click, httpx, black, paperless-ngx und mem0. Projekte und Maße standen vorher fest.

| Median | 8 Projekte mit Regeln + Plugins | 11 bekannte Projekte |
|---|---:|---:|
| Anteil der Komplexität in Funktionen über 10 | 11 % | 14 % |
| Funktionen über 50 Zeilen | 4,3 % | 5,2 % |
| Code in Dateien über 500 Zeilen | 11 % | 32 % |
| Tests je 1.000 Zeilen | 87 | 62 |
| Funktionen mit vollständigen Typangaben | 100 % | 92 % |
| Breite `except` je 1.000 Zeilen | 1,4 | 3,1 |

**Ergebnis: Bei diesen Maßen liegt der so gebaute Code gleichauf mit etablierten Projekten oder davor.** Nicht überall: In RuleBolt selbst stecken 27 % der Komplexität in großen Funktionen.

**Grenzen.** Gezählt wird, wie der Code gebaut ist, und nicht, ob er richtig arbeitet. Die Projekte sind verschieden groß und haben verschiedene Zwecke, und ich habe sie ausgesucht. Ob es am Aufbau liegt, zeigt die Tabelle nicht. Die meisten der 8 Projekte sind privat, du kannst diese Tabelle also nicht selbst nachprüfen.

---

[Wie ich getestet habe und was in den Aufbauten steckt](../docs/method.de.md) · Weiter: [Wie oft stoppt ein Wächter das Falsche?](false-alarms.de.md)
