<p align="right"><b>English</b> · <a href="real-projects.de.md">Deutsch</a></p>

[← All experiments](../README.md)

# What does code from real projects look like?

The experiments above use tasks made for testing. I also measured code from practice: 8 of my Python projects, built with rules + plugins since August, next to 11 well-known ones,
among them click, httpx, black, paperless-ngx and mem0. The projects and measures were fixed beforehand.

| Median | 8 projects with rules + plugins | 11 well-known projects |
|---|---:|---:|
| Share of complexity in functions above 10 | 11 % | 14 % |
| Functions longer than 50 lines | 4.3 % | 5.2 % |
| Code in files longer than 500 lines | 11 % | 32 % |
| Tests per 1,000 lines | 87 | 62 |
| Functions with full type hints | 100 % | 92 % |
| Broad `except` per 1,000 lines | 1.4 | 3.1 |

**Result: in these measures the code built this way is level with established projects or ahead of them.** Not everywhere: in RuleBolt itself, 27 % of the complexity sits in large functions.

**Limits.** This counts how code is built, not whether it is correct. The projects differ in size and purpose, and I chose them. The table does not show whether the setup is the reason. Most of the 8 projects are private, so you cannot check this table yourself.

---

[How I tested, and what the setups contain](../docs/method.md) · Next: [How often does a guard stop the wrong thing?](false-alarms.md)
