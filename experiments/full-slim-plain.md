<p align="right"><b>English</b> · <a href="full-slim-plain.de.md">Deutsch</a></p>

[← All experiments](../README.md)

# Full, slim or nothing at all

*Can the same result be had for less?* A small web app for lending things in a household, checked with 20 hidden tests (Claude Opus 5.5).

| Median | Rules + plugins, 3 runs | Slim version, 3 runs | Plain, 1 run |
|---|---:|---:|---:|
| Hidden tests passed | 20 of 20 | 20 of 20 | 20 of 20 |
| List price | 3.96 USD | 2.10 USD | 0.60 USD |
| Time | 16.8 min | 12.6 min | 3.3 min |
| Protects against requests from other websites | **3 of 3 runs** | 0 of 3 | 0 of 1 |

**Result: with rules + plugins the app got real protection without being asked.** All three runs checked where a request comes from, so that another website cannot trigger actions in the app.
No other run did. The slim version cost about half, but missed the goal set beforehand: half the time.

**Limits.** Very few runs. The times with rules + plugins ranged from 12 to 31 minutes.

---

[How I tested, and what the setups contain](../docs/method.md) · Next: [What does code from real projects look like?](real-projects.md)
