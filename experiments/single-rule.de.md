<p align="right"><a href="single-rule.md">English</a> · <b>Deutsch</b></p>

[← Alle Versuche](../README.de.md)

# Eine Regel hilft, wo das Modell ohne sie scheitert

*Ändert ein Absatz Anweisung überhaupt etwas?* Der Absatz beschreibt, wie sich Code verhalten soll, wenn etwas schiefgeht. Ein Ausfall darf zum Beispiel nicht wie ein Erfolg aussehen.

1. **Sechs leichtere Aufgaben:** Alle 12 Lösungen bestanden jede Prüfung, mit und ohne Regel. Kein Nutzen belegt.
2. **Dann habe ich schwerere gesucht.** In einem Vorlauf ohne die Regel scheiterte das Modell an einer von sechs.
3. **Diese eine Aufgabe, je sechs Läufe:** Mit Regel vermieden 6 von 6 den Fehler, ohne Regel 0 von 6 (p = 0,001).

**Ergebnis: Die Regel verhindert genau diesen Fehler.** Sie hatte auch eine Nebenwirkung: Alle sechs Lösungen mit Regel brachten bei einem zweiten Anbieter einen kleinen neuen Fehler mit, den die verdeckten Prüfungen nicht erfassten.

**Grenzen.** Es ist eine einzige Aufgabe nah an der Regel, und ich habe sie ausgewählt, weil das Modell dort gescheitert war. Wie oft so etwas im Alltag vorkommt, sagt sie nicht.
Seitdem braucht jede neue Regel einen Fall, der ohne sie scheitert.

---

[Wie ich getestet habe und was in den Aufbauten steckt](../docs/method.de.md) · Weiter: [Macht ein Sicherheitsschritt den Code sicherer?](security-step.de.md)
