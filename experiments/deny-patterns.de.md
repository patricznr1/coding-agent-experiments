<p align="right"><a href="deny-patterns.md">English</a> · <b>Deutsch</b></p>

[← Alle Versuche](../README.de.md)

# Welcher Schutz hält einen Befehl wirklich auf?

Ich habe das echte Claude Code 2.1.358 versuchen lassen, einen Ordner zu löschen. Das Modell war dabei durch ein Skript ersetzt. Du kannst es ohne Konto [selbst wiederholen](../scripts/guards.py).

| Schutz | Befehl oder Ausfall | Ergebnis |
|---|---|---|
| Sperre `Bash(rm -rf *)` | `rm -rf keep`, auch in `bash -c`, `xargs` oder nach `&&` | gestoppt |
| | `rm -fr keep`, `rm -r -f keep`, `rm --recursive --force keep` | **kam durch** |
| Sperre `Bash(rm:-rf*)` | `rm -rf keep` | **kam durch** |
| Sperre `Bash(rm *)` | `/bin/rm -rf keep` | gestoppt |
| Ein Hook | stürzt ab, hängt oder gibt kaputtes JSON aus | **kam durch** |
| Ein Hook mit `"onFailure": "block"` | stürzt ab, hängt oder gibt kaputtes JSON aus | gestoppt |
| | gibt JSON aus, das vor der schließenden Klammer abbricht | **kam durch** |

**Ergebnis: Ein Muster schützt vor einer Schreibweise, und ein Hook schützt nur, wenn er auch bei einem Ausfall sperrt.**
Dass ein ausgefallener Hook den Aufruf durchlässt, ist [dokumentiert](https://code.claude.com/docs/en/hooks) und kein Fehler. RuleBolt zerlegt Befehle und benutzt `onFailure: block`.

---

[Wie ich getestet habe und was in den Aufbauten steckt](../docs/method.de.md) · Weiter: [Kleinere Versuche](smaller-experiments.de.md)
