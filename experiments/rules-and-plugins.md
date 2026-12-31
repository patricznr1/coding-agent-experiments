<p align="right"><b>English</b> · <a href="rules-and-plugins.de.md">Deutsch</a></p>

[← All experiments](../README.md)

# Rules and plugins together

*Does the picture change when plugins and connected services are added?* Two rounds, each with one run per setup and step.

| | Plain | Rules + plugins | ECC |
|---|---:|---:|---:|
| **Two small new programs:** hidden tests passed | 165 of 165 | 165 of 165 | 165 of 165 |
| Planted errors found by own tests | 90 %, 84 % | 88 %, 78 % | 92 %, 78 % |
| List price | 1.47 USD | 4.45 USD | 3.66 USD |
| **Two new features in [sqlite-utils](https://github.com/simonw/sqlite-utils):** hidden tests passed | 48 of 48 | 48 of 48 | 48 of 48 |
| Existing tests broken | 0 | 0 | 0 |
| Planted errors found by own tests | 46 of 60 | 51 of 60 | 56 of 60 |
| List price | 6.46 USD | 15.16 USD | 9.25 USD |
| Time | 23 min | 60 min | 48 min |

**Result: all three passed every hidden test, and rules + plugins cost two to three times as much as plain.** An additional check with 3,300 random sequences of changes, which was not planned beforehand,
found no wrong data with rules + plugins or with ECC. Plain Claude Code only lost the sign of the number −0.0.

**What this teaches:** the setup loaded 246 skills, and in these runs not one was called. A session starts with about 81,000 tokens instead of 40,000.
The next experiment is a setup that loads only what is used. Whether that helps is not measured yet.

**Limits.** Few tasks, and they were too easy to tell the setups apart. Of six planned small programs I ran two, because they were too easy. Of four planned steps in the existing project I ran two, then the budget was used up.

---

[How I tested, and what the setups contain](../docs/method.md) · Next: [Full, slim or nothing at all](full-slim-plain.md)
