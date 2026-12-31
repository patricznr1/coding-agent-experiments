<p align="right"><a href="full-slim-plain.md">English</a> · <b>Deutsch</b></p>

[← Alle Versuche](../README.de.md)

# Voll, schlank oder gar nichts

*Geht dasselbe Ergebnis auch mit weniger?* Eine kleine Web-App, mit der ein Haushalt verliehene Dinge verwaltet, geprüft mit 20 verdeckten Tests (Claude Opus 5.5).

| Median | Regeln + Plugins, 3 Läufe | Schlanke Fassung, 3 Läufe | Ohne Zusätze, 1 Lauf |
|---|---:|---:|---:|
| Verdeckte Tests bestanden | 20 von 20 | 20 von 20 | 20 von 20 |
| Listenpreis | 3,96 USD | 2,10 USD | 0,60 USD |
| Zeit | 16,8 min | 12,6 min | 3,3 min |
| Schutz vor Anfragen fremder Websites | **3 von 3 Läufen** | 0 von 3 | 0 von 1 |

**Ergebnis: Mit Regeln + Plugins entstand ungefragt ein echter Schutz.** Alle drei Läufe prüfen, woher eine Anfrage kommt, damit eine fremde Website in der App nichts auslösen kann.
Kein anderer Lauf tat das. Die schlanke Fassung kostete etwa die Hälfte, verfehlte aber das vorher gesetzte Ziel: die halbe Zeit.

**Grenzen.** Sehr wenige Läufe. Die Zeiten mit Regeln + Plugins lagen zwischen 12 und 31 Minuten.

---

[Wie ich getestet habe und was in den Aufbauten steckt](../docs/method.de.md) · Weiter: [Wie sieht Code aus echten Projekten aus?](real-projects.de.md)
