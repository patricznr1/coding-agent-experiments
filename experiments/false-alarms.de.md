<p align="right"><a href="false-alarms.md">English</a> · <b>Deutsch</b></p>

[← Alle Versuche](../README.de.md)

# Wie oft stoppt ein Wächter das Falsche?

*Was passiert, wenn strenge Regeln alles Verdächtige sperren?* Grundlage sind Protokolle aus der täglichen Arbeit mit solchen Regeln. Ich habe sie zweimal ausgewertet:

- **Erste Durchsicht:** 349 von 708 Stopps waren unnötig.
- **Zweite Durchsicht, Dezember:** Von 364 Stopps waren 158 unnötig, 144 berechtigt und 62 unklar.

**Ergebnis: Zwischen vier und fünf von zehn Stopps waren unnötig.** Jeder Stopp kostet einen Umweg, und ein Wächter, der so oft falschliegt, wird abgeschaltet.
Deshalb gibt [RuleBolt](https://github.com/patricznr1/rulebolt) drei Antworten: Es stoppt, fragt oder warnt. Von 10.624 Befehlen, die Menschen geschrieben haben, [liefen 97,6 % ohne ein Wort durch](https://github.com/patricznr1/rulebolt/blob/main/benchmarks/README.md) (englisch).

**Grenzen.** Jeder Stopp wurde einmal beurteilt, ohne zweite Meinung. Das zeigt die Richtung und keine genaue Quote.

---

[Wie ich getestet habe und was in den Aufbauten steckt](../docs/method.de.md) · Weiter: [Welcher Schutz hält einen Befehl wirklich auf?](deny-patterns.de.md)
