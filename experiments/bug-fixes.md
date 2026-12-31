<p align="right"><b>English</b> · <a href="bug-fixes.de.md">Deutsch</a></p>

[← All experiments](../README.md)

# 24 real bug fixes

*Do rules and hooks solve more real issues?* The tasks are fixes from well-known Python projects, merged after the model's knowledge ends.
The agent got the text of the issue, and the project's own tests decided. One run per task and setup, 72 in all.

| | Plain | Rules | ECC |
|---|---:|---:|---:|
| Solved | 5 of 24 | 5 of 24 | 5 of 24 |
| List price, 23 tasks | 23.23 USD | 37.89 USD | 32.28 USD |
| Time, 23 tasks | 181 min | 287 min | 197 min |
| Blind judge, of 15 points | 12.4 | 12.1 | 12.8 |
| Calls refused by the setup | 0 | 45 | 33 |

**Result: no difference shown, and the setup with rules cost 63 % more.** All three solved the same five tasks. That is not proof that they are equally good:
with nothing but ties, the test has nothing to compare.

**Limits.** "Solved" is strict: on average about 96 % of a task's tests passed in every setup. In at least four tasks the tests ask for something the issue does not mention.
Price and time leave out one task where the "Rules" setup ran into the 45-minute limit.

---

Data: [`bug-fixes.csv`](../data/bug-fixes.csv), recomputed by [`evaluate.py`](../scripts/evaluate.py) · [How I tested, and what the setups contain](../docs/method.md) · Next: [29 programs: build, extend, hand over](programs.md)
