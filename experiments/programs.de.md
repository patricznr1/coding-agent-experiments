<p align="right"><a href="programs.md">English</a> · <b>Deutsch</b></p>

[← Alle Versuche](../README.de.md)

# 29 Programme: bauen, erweitern, übergeben

*Führen Regeln und Hooks zu saubererem Code?* Dafür habe ich 29 Aufgaben aus [SlopCodeBench](https://github.com/SprocketLab/slop-code-bench)
([Studie](https://arxiv.org/abs/2603.24755)) benutzt. Jeder Aufbau baute ein Programm und erweiterte es. Danach erweiterte Claude Code ohne Zusätze alle drei Fassungen,
um zu sehen, welcher Code sich leichter übernehmen lässt. Das sind 261 Läufe.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../charts/programs-de-dark.svg">
  <img alt="29 Programme. Verdeckte Tests bestanden: ohne Zusätze 94,7, Regeln 94,3, ECC 95,3 Prozent. Aufbau: 72,8, 75,0 und 85,0 Punkte. Eingebaute Fehler von eigenen Tests gefunden: 0, 13 und 77 Prozent. Listenpreis: 40, 118 und 96 USD." src="../charts/programs-de-light.svg">
</picture>

| | Ohne Zusätze | Regeln | ECC |
|---|---:|---:|---:|
| Verdeckte Tests bestanden | 94,7 % | 94,3 % | 95,3 % |
| Aufbau des Codes, von 100 | 72,8 | 75,0 | **85,0** |
| Verdeckte Tests bestanden nach der Übergabe | 95,4 % | 94,5 % | 95,5 % |
| Funktionen mit einer Komplexität über 10 | 155 | 137 | **83** |
| Funktionen mit Typangaben | 46 % | **99,9 %** | 97 % |
| Typfehler laut mypy | 95 | **31** | 335 |
| Programme mit eigenen Tests | 0 von 29 | 8 von 29 | **28 von 29** |
| Eingebaute Fehler, die diese Tests finden | 0 % | 13 % | **77 %** |
| Blinder Prüfer, 1 bis 5 | 3,3 | 3,4 | **4,2** |
| Listenpreis, bauen und erweitern | **40 USD** | 118 USD | 96 USD |
| Zeit, bauen und erweitern | **2,8 Std.** | 6,6 Std. | 7,2 Std. |

**Ergebnis: ECC schrieb den aufgeräumteren Code.** Beim Aufbau liegt es 10 Punkte vor dem Aufbau „Regeln“ (95-%-Bereich 6,6 bis 13,4, p = 0,0001).
Zwischen „Regeln“ und Claude Code ohne Zusätze ist bei keinem der drei Hauptmaße ein Unterschied belegt.

- **Aufgeräumter hieß nicht leichter zu erweitern.** Nach der Übergabe bestanden alle drei etwa gleich viele Tests. Den Code von ECC zu erweitern war sogar etwas teurer, in 29 von 29 Aufgaben, im Mittel um 0,23 USD.
- **Niemand hat geschummelt.** Kein Aufbau änderte oder löschte einen Abnahmetest, obwohl zwei davon keine Sperre dagegen hatten.
- **Ein Muster war zu breit.** Der Aufbau „Regeln“ lehnte 163 Aufrufe ab. 103 davon gehen auf ein einziges Muster zurück, das Zugangsdaten schützen soll und auch ein harmloses Testskript traf.
- **Grün heißt nicht fertig.** In etwa der Hälfte der Schritte bestanden alle sichtbaren Tests, und mindestens ein verdeckter scheiterte. Das galt für jeden Aufbau.

**Grenzen.** Kleine Python-Programme, je ein Lauf, und niemand da, der Fragen beantwortet. Bei überall rund 95 % bestandenen Tests war wenig Luft nach oben.

---

Daten: [`programs.csv`](../data/programs.csv), nachgerechnet von [`evaluate.py`](../scripts/evaluate.py) · [Wie ich getestet habe und was in den Aufbauten steckt](../docs/method.de.md) · Weiter: [Regeln und Plugins zusammen](rules-and-plugins.de.md)
