#!/usr/bin/env python3
"""Draw the pictures in charts/. The two large experiments come straight from data/.

python scripts/charts.py
"""

from html import escape
from pathlib import Path
from statistics import fmean

from evaluate import SETUPS, column, read

OUT = Path(__file__).resolve().parent.parent / "charts"
THEMES = {
    "light": {"ground": "#FAF8F3", "ink": "#171B21", "muted": "#5A6472", "line": "#D9D5CA", "good": "#2F7D4F",
              "plain": "#8A94A1", "rules": "#B27A12", "ecc": "#2A78D6"},
    "dark": {"ground": "#14181D", "ink": "#F2EFE8", "muted": "#9AA4B2", "line": "#2C343E", "good": "#4FA873",
             "plain": "#6B7A8C", "rules": "#B27A12", "ecc": "#2A78D6"},
}  # fmt: skip
NAMES = {
    "en": {"plain": "Plain", "rules": "Rules", "ecc": "ECC"},
    "de": {"plain": "Ohne Zusätze", "rules": "Regeln", "ecc": "ECC"},
}
# Two later experiments with the full setup, from their logs: list price in USD per setup.
FULL = {"small": (0.882 + 0.590, 2.499 + 1.955, 1.944 + 1.712), "sqlite": (6.458, 15.164, 9.245)}
TEXT = {
    "en": {
        "programs": ("29 programs: build, then extend", "Average per program, price in total. Rules without plugins."),
        "panels": ("Hidden tests passed", "Structure score, of 100", "Planted errors its tests find", "List price"),
        "price": ("What the extras cost", "List price compared with plain Claude Code = 1"),
        "rows": ("24 bug fixes", "29 programs", "2 small programs", "Existing project"),
        "alt": "{} Values are in the table below.",
    },
    "de": {
        "programs": ("29 Programme: bauen, dann erweitern", "Mittel je Programm, Preis insgesamt. Regeln ohne Plugins."),
        "panels": ("Verdeckte Tests bestanden", "Aufbau, von 100 Punkten", "Eingebaute Fehler gefunden", "Listenpreis"),
        "price": ("Was die Zusätze kosten", "Listenpreis im Vergleich zu Claude Code ohne Zusätze = 1"),
        "rows": ("24 Fehlerbehebungen", "29 Programme", "2 kleine Programme", "Bestehendes Projekt"),
        "alt": "{} Die Werte stehen in der Tabelle darunter.",
    },
}  # fmt: skip


SECURITY = {
    "en": ("20 tasks, with and without the security step", "Filled: passed the functional and the security tests. Each column is one task.", "Plain", "With security step"),
    "de": ("20 Aufgaben, mit und ohne Sicherheitsschritt", "Gefüllt: Funktions- und Sicherheitstests bestanden. Jede Spalte ist eine Aufgabe.", "Ohne Zusätze", "Mit Sicherheitsschritt"),
}  # fmt: skip
RESULTS = {
    "en": (
        ("6 of 6", "runs avoided a mistake with one rule", "Without the rule: 0 of 6."),
        ("8 of 9", "past knock-on failures reported", "By comparing before and after a change.", "The existing tests alone: 2 of 9."),
        ("13 of 20", "solutions secure with a security step", "Without it: 8 of 20.", "A good sign, not proof yet."),
        ("1.4 to 3 ×", "the price for a whole setup", "Tidier and better tested in part,", "but no more tasks solved."),
    ),
    "de": (
        ("6 von 6", "Läufe vermieden mit einer Regel den Fehler", "Ohne die Regel: 0 von 6."),
        ("8 von 9", "alte Folgeschäden gemeldet", "Durch den Vergleich vor und nach der Änderung.", "Die vorhandenen Tests allein: 2 von 9."),
        ("13 von 20", "Lösungen sicher mit Sicherheitsschritt", "Ohne ihn: 8 von 20.", "Ein gutes Zeichen, noch kein Beweis."),
        ("1,4- bis 3-fach", "kostet ein ganzer Aufbau", "Zum Teil aufgeräumter und besser getestet,", "aber nicht mehr Aufgaben gelöst."),
    ),
}  # fmt: skip
BANNER = {
    "en": (("What really helps", "a coding agent?"), "Measured experiments with Claude Code"),
    "de": (("Was hilft einem", "Coding-Agenten wirklich?"), "Gemessene Versuche mit Claude Code"),
}


def text(x, y, value, color, size=15, weight=400, anchor="start"):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(value)}</text>'


def bar(x, y, width, color, height=16):
    """Square at the baseline, rounded at the end that carries the value."""
    if width < 1:
        return ""
    r = min(4, width)
    return (
        f'<path fill="{color}" d="M{x:.1f} {y}h{width - r:.1f}q{r} 0 {r} {r}v{height - 2 * r:.1f}q0 {r} -{r} {r}'
        f'h-{width - r:.1f}z"/>'
    )


def page(height, title, subtitle, body, theme, alt):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {height}" role="img" aria-label="{escape(alt.format(title + "."), quote=True)}" '
        'font-family="system-ui,-apple-system,Segoe UI,Helvetica,Arial,sans-serif">'
        f'<rect width="900" height="{height}" rx="14" fill="{theme["ground"]}"/>'
        f"{text(32, 44, title, theme['ink'], 21, 700)}{text(32, 68, subtitle, theme['muted'])}{''.join(body)}</svg>\n"
    )


def number(value, language):
    return value.replace(".", ",") if language == "de" else value


def programs(language, theme):
    data = read("programs.csv")
    measures = (("function", 100, "{:.1f} %"), ("structure", 100, "{:.1f}"), ("planted_errors_found_pct", 100, "{:.0f} %"), ("price_steps_1_2_usd", 120, "{:.0f} USD"))  # fmt: skip
    body = []
    for index, (name, top, shape) in enumerate(measures):
        x, y = 32 + index % 2 * 430, 112 + index // 2 * 142
        body.append(text(x, y, TEXT[language]["panels"][index], theme["ink"], 15, 600))
        for row, setup in enumerate(SETUPS):
            values = column(data[setup], name)
            value = sum(values) if name.startswith("price") else fmean(values)
            line, width = y + 16 + row * 28, value / top * 190
            body.append(text(x, line + 13, NAMES[language][setup], theme["muted"], 14))
            body.append(bar(x + 108, line, width, theme[setup]))
            body.append(text(x + 116 + width, line + 13, number(shape.format(value), language), theme["ink"], 14, 600))
        body.append(f'<path d="M{x + 107.5} {y + 12}v80" stroke="{theme["line"]}"/>')
    return page(368, *TEXT[language]["programs"], body, theme, TEXT[language]["alt"])


def price_rows():
    """List price per setup for each comparison, plain Claude Code first."""
    fixes, built = read("bug-fixes.csv"), read("programs.csv")
    unpriced = {row["task"] for rows in fixes.values() for row in rows if not row["list_price_usd"]}
    return [
        [sum(column([r for r in fixes[s] if r["task"] not in unpriced], "list_price_usd")) for s in SETUPS],
        [sum(column(built[s], "price_steps_1_2_usd")) for s in SETUPS],
        *FULL.values(),
    ]


def prices(language, theme):
    rows = price_rows()
    body, y = [], 104
    for index, (title, (plain, *others)) in enumerate(zip(TEXT[language]["rows"], rows)):
        body.append(text(32, y + 28, title, theme["ink"], 15, 600))
        for row, (setup, price) in enumerate(zip(SETUPS[1:], others)):
            width = price / plain * 110
            name = NAMES[language][setup] + (" + plugins" if setup == "rules" and index > 1 else "")
            body.append(text(280, y + 13 + row * 24, name.replace("Regeln + p", "Regeln + P"), theme["muted"], 14))
            body.append(bar(410, y + row * 24, width, theme[setup]))
            label = number(f"{price / plain:.1f} ×", language)
            body.append(text(418 + width, y + 13 + row * 24, label, theme["ink"], 14, 600))
        y += 66
    end = y - 18
    lines = (
        f'<path d="M410 92V{end}" stroke="{theme["line"]}"/>'
        f'<path d="M520 92V{end}" stroke="{theme["muted"]}" stroke-width="1.5" stroke-dasharray="6 4"/>'
        + text(520, end + 18, f"{NAMES[language]['plain']} = 1", theme["muted"], 14, 400, "middle")
    )
    return page(end + 36, *TEXT[language]["price"], [*body, lines], theme, TEXT[language]["alt"])


def security(language, theme):
    """One square per task: filled when the solution passed the functional and the security tests."""
    setups = ("plain", "security-step")
    data = read("security-step.csv", setups)
    passed = {s: {row["task"]: row["functional_and_secure"] == "1" for row in data[s]} for s in setups}
    tasks = sorted(passed["plain"], key=lambda task: -sum(passed[s][task] for s in setups))
    title, subtitle, *names = SECURITY[language]
    body = []
    for index, setup in enumerate(setups):
        y = 100 + index * 52
        body.append(text(32, y + 20, names[index], theme["ink"], 15, 600))
        for place, task in enumerate(tasks):
            fill = theme["good"] if passed[setup][task] else "none"
            stroke = theme["good"] if passed[setup][task] else theme["muted"]
            body.append(
                f'<rect x="{230 + place * 27}" y="{y + 4}" width="20" height="20" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
            )
        body.append(text(868, y + 20, f"{sum(passed[setup].values())} / {len(tasks)}", theme["ink"], 16, 700, "end"))
    return page(218, title, subtitle, body, theme, TEXT[language]["alt"])


def results(language, theme):
    """The four findings on the front page. Each number is explained on its experiment's page."""
    cards = []
    for index, (value, head, *lines) in enumerate(RESULTS[language]):
        x, y = index % 2 * 456, index // 2 * 176
        cards.append(
            f'<rect x="{x}" y="{y}" width="444" height="164" rx="14" fill="{theme["ground"]}"/>'
            f'<rect x="{x + 28}" y="{y + 28}" width="4" height="108" rx="2" fill="{theme["rules"]}"/>'
            + text(x + 50, y + 62, value, theme["ink"], 36, 700)
            + text(x + 50, y + 92, head, theme["ink"], 16, 600)
            + "".join(text(x + 50, y + 115 + n * 20, line, theme["muted"], 14) for n, line in enumerate(lines))
        )
    alt = " ".join(" ".join(card) + "." for card in RESULTS[language])
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 340" role="img" aria-label="{escape(alt, quote=True)}" '
        f'font-family="system-ui,-apple-system,Segoe UI,Helvetica,Arial,sans-serif">{"".join(cards)}</svg>\n'
    )


def banner(language, theme):
    title, subtitle = BANNER[language]
    # The bars are real: what 24 bug fixes and 29 programs cost, compared with plain Claude Code.
    shares = [price / row[0] for row in price_rows()[:2] for price in row]
    bars = "".join(
        f'<rect x="{640 + n * 30 + n // 3 * 22}" y="{200 - share * 46:.1f}" width="22" height="{share * 46:.1f}" rx="4" fill="{theme[SETUPS[n % 3]]}"/>'
        for n, share in enumerate(shares)
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 240" role="img" aria-label="{escape(" ".join(title) + ". " + subtitle, quote=True)}" '
        'font-family="system-ui,-apple-system,Segoe UI,Helvetica,Arial,sans-serif">'
        f'<rect width="900" height="240" rx="16" fill="{theme["ground"]}"/>'
        + "".join(text(48, 92 + n * 48, line, theme["ink"], 40, 700) for n, line in enumerate(title))
        + text(48, 184, subtitle, theme["muted"], 17)
        + f'{bars}<path d="M632 200.5h212" stroke="{theme["line"]}" stroke-width="2"/></svg>\n'
    )


PICTURES = (
    ("programs", programs),
    ("price", prices),
    ("security", security),
    ("results", results),
    ("banner", banner),
)


def main():
    OUT.mkdir(exist_ok=True)
    for language in TEXT:
        for mode, theme in THEMES.items():
            for name, draw in PICTURES:
                (OUT / f"{name}-{language}-{mode}.svg").write_text(
                    draw(language, theme), encoding="utf-8", newline="\n"
                )


if __name__ == "__main__":
    main()
