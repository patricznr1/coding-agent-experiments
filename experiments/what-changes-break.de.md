<p align="right"><a href="what-changes-break.md">English</a> · <b>Deutsch</b></p>

[← Alle Versuche](../README.de.md)

# Was geht durch eine Änderung noch kaputt?

*Eine Korrektur ist fertig. Steckt derselbe Fehler noch woanders, oder ist etwas kaputt, das von der Stelle abhängt?* Dafür habe ich alte Änderungen aus echten Projekten herausgesucht, bei denen genau das passiert war, und drei Verfahren daran gemessen.
Fälle und Grenzwerte standen vor der jeweiligen Messung fest.

| Verfahren | Gemessen an | Ergebnis | Vorher verlangt |
|---|---|---:|---:|
| **Aufrufgraph:** [CodeGraph](https://github.com/colbymchenry/codegraph) 1.6.0 nennt Aufrufer und Auswirkungen | 11 Korrekturen, die eine Stelle übersehen hatten | 2 von 11 | mindestens die Hälfte |
| **Folgenprüfung:** vergleicht Typprüfung, Tests, App-Start und Schnittstellen vor und nach der Änderung, ohne Modell | 9 Änderungen, die etwas Abhängiges kaputt gemacht hatten | **8 von 9** | mindestens 7 |
| **Suche durch das Modell:** bekommt die Korrektur und sucht im ganzen Projekt denselben Fehler | 10 Korrekturen, bei denen der Fehler noch an anderer Stelle steckte | **9 von 10** | mindestens 5 |

**Ergebnis: Vergleichen und gezielt suchen half, der Aufrufgraph allein nicht.**

- **Aufrufgraph.** In 7 von 11 Fällen saß derselbe Fehler an einer Stelle, die mit der ersten nicht über Aufrufe verbunden ist. Dort kann ein Aufrufgraph nichts nennen. Eine einfache Textsuche nach den Funktionsnamen fand 3 von 11.
- **Folgenprüfung.** Die vorhandenen Tests allein hätten 2 der 9 Schäden gemeldet. Von 24 gewöhnlichen Änderungen sperrte die Prüfung 8: 5 mit echtem Grund und 3 ohne, mehr als 3 waren nicht erlaubt. Ein Lauf dauerte im Median 6 Minuten.
- **Suche durch das Modell.** Die 10 Läufe kosteten zusammen 9,92 USD. Das Modell meldete dazu 29 weitere Stellen. Beim Nachlesen im Code waren 27 davon stichhaltig.

**Grenzen.** Wenige Fälle aus wenigen Projekten, von mir ausgesucht und eingeordnet. Die 9 Schäden kannte ich, als ich die Folgenprüfung baute. Nach den ersten beiden Fällen habe ich sie einmal korrigiert und die Messung neu begonnen.
Den neunten Schaden übersah sie ohne Hinweis. In 7 der 10 Suchfälle hatte ich den Fehler an einer Stelle wieder eingesetzt, und in allen 10 gab es sicher etwas zu finden. Im Alltag kann es mehr Fehlhinweise geben.

---

[Wie ich getestet habe und was in den Aufbauten steckt](../docs/method.de.md) · Weiter: [Was passiert bei zwei Aufrufen zugleich oder einem Absturz?](concurrency-and-crashes.de.md)
