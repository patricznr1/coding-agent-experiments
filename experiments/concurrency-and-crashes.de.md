<p align="right"><a href="concurrency-and-crashes.md">English</a> · <b>Deutsch</b></p>

[← Alle Versuche](../README.de.md)

# Was passiert bei zwei Aufrufen zugleich oder einem Absturz?

*Findet eine automatische Probe Fehler, die gewöhnliche Tests kaum treffen?* Sie führt Code, der in eine Datenbank schreibt, wirklich aus: zwei Aufrufe zugleich in den möglichen Reihenfolgen und einen Absturz vor jedem Schreibschritt.
Was richtig ist, muss für die gleichzeitigen Aufrufe niemand vorgeben: Erlaubt ist, was derselbe Code nacheinander ergibt. Nach einem Absturz muss ein zweiter Aufruf zum fertigen Stand führen. Ein Modell ist nicht beteiligt.

Gemessen an einer echten Anwendung mit PostgreSQL 16:

| Geprüfter Code | Reihenfolgen | Abstürze | Befunde |
|---|---:|---:|---:|
| Ablauf mit einem bekannten Fehler | 110 | 25 | **5** |
| Derselbe Ablauf nach der Korrektur | 114 | 24 | **0** |
| Zwei weitere Gruppen von Abläufen | 96 | 17 | 1, ein schon bekannter Fehler |

Zur Gegenprobe habe ich eine Sperre in der Datenbankabfrage entfernt: Die Probe meldete es. Ein nur geänderter Logtext löste nichts aus.

**Ergebnis: Die Probe fand den bekannten Fehler und blieb nach der Korrektur still.** Ein Szenario dauert rund 30 bis 85 Sekunden.

**Grenzen.** Eine einzige Anwendung, und die Fehler darin waren vorher bekannt. Wie viele unbekannte die Probe findet und wie oft sie falsch anschlägt, ist nicht gemessen.
Am korrigierten Code meldete sie zuerst einen Absturz, der gewollt war. Solche Zwischenstände muss ein Mensch im Szenario erklären, danach waren es 0 Befunde.
Sie sieht nur Datenbankzugriffe über SQLAlchemy, spielt genau zwei Aufrufe mit einem Wechsel durch und braucht je Funktion ein Szenario von Hand.

---

[Wie ich getestet habe und was in den Aufbauten steckt](../docs/method.de.md) · Weiter: [24 echte Fehlerbehebungen](bug-fixes.de.md)
