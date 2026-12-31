<p align="right"><a href="rules-and-plugins.md">English</a> · <b>Deutsch</b></p>

[← Alle Versuche](../README.de.md)

# Regeln und Plugins zusammen

*Ändert sich das Bild, wenn Plugins und verbundene Dienste dazukommen?* Zwei Runden, je Aufbau und Schritt ein Lauf.

| | Ohne Zusätze | Regeln + Plugins | ECC |
|---|---:|---:|---:|
| **Zwei kleine neue Programme:** verdeckte Tests bestanden | 165 von 165 | 165 von 165 | 165 von 165 |
| Eingebaute Fehler, von eigenen Tests gefunden | 90 %, 84 % | 88 %, 78 % | 92 %, 78 % |
| Listenpreis | 1,47 USD | 4,45 USD | 3,66 USD |
| **Zwei neue Funktionen in [sqlite-utils](https://github.com/simonw/sqlite-utils):** verdeckte Tests bestanden | 48 von 48 | 48 von 48 | 48 von 48 |
| Bestehende Tests kaputtgemacht | 0 | 0 | 0 |
| Eingebaute Fehler, von eigenen Tests gefunden | 46 von 60 | 51 von 60 | 56 von 60 |
| Listenpreis | 6,46 USD | 15,16 USD | 9,25 USD |
| Zeit | 23 min | 60 min | 48 min |

**Ergebnis: Alle drei bestanden jeden verdeckten Test, und Regeln + Plugins kosteten zwei- bis dreimal so viel wie Claude Code ohne Zusätze.** Eine zusätzliche Probe mit 3.300 zufälligen Folgen von Änderungen, die vorher nicht geplant war,
fand bei Regeln + Plugins und bei ECC keine falschen Daten. Claude Code ohne Zusätze verlor nur das Vorzeichen der Zahl −0,0.

**Was sich daraus lernen lässt:** Der Aufbau lud 246 Skills, und in diesen Läufen wurde keiner davon aufgerufen. Eine Sitzung beginnt mit rund 81.000 Tokens statt mit 40.000.
Der nächste Versuch ist ein Aufbau, der nur lädt, was auch benutzt wird. Ob das hilft, ist noch nicht gemessen.

**Grenzen.** Wenige Aufgaben, und sie waren zu leicht, um die Aufbauten zu unterscheiden. Von sechs geplanten kleinen Programmen liefen zwei, weil sie zu leicht waren. Von vier geplanten Schritten im bestehenden Projekt liefen zwei, dann war das Budget verbraucht.

---

[Wie ich getestet habe und was in den Aufbauten steckt](../docs/method.de.md) · Weiter: [Voll, schlank oder gar nichts](full-slim-plain.de.md)
