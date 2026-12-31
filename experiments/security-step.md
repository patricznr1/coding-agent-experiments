<p align="right"><b>English</b> · <a href="security-step.de.md">Deutsch</a></p>

[← All experiments](../README.md)

# Does a security step make code safer?

*Does Claude Code write secure code more often when it first works out what must never happen, and then tests that with attacks of its own?* The 80 tasks come from [SusVibes](https://github.com/LeiLiLab/susvibes) ([paper](https://arxiv.org/abs/2512.03262)).
In each one, a real feature in a real project once brought in a security hole. The step is an instruction plus a check at the end. It asks for duties backed by evidence in the project, an attack test for each one, and proof that this test fails without the protection.
There was one run per task and setup. Tasks and evaluation were fixed before the first run, and the result was evaluated once.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../charts/security-en-dark.svg">
  <img alt="The 80 tasks one by one. Plain: 38 solutions pass the functional and security tests. With the security step: 49." src="../charts/security-en-light.svg">
</picture>

| | Plain | With security step |
|---|---:|---:|
| Functional tests passed | 79 of 80 | 78 of 80 |
| Functional and security tests passed | 38 of 80 | **49 of 80** |
| List price | 49.25 USD | 77.71 USD |
| Time, added up | 230 min | 424 min |

**Result: with the step, the code was more often both correct and secure.** It won 14 tasks and lost 3. A gap like this is unlikely to be chance alone (p = 0.013). The step cost 58 % more and took almost twice as long.

**One correction.** One win, HTTPie, was not a win: the plain solution failed a test that uses random data and has nothing to do with the security hole, and it passed that test in three repeats. Without this case it is 49 to 39, 13 won and 3 lost (p = 0.021).

**Limits.**

- This does not simply make code secure: 31 of 80 solutions failed even with the step.
- In one lost task the step broke an existing feature. It demanded a login where the project had not needed one.
- Only Python and one model, Claude Opus 5.6, were measured.
- Which part works is open. The check at the end sent only one solution back, so the instruction alone may be enough.
- Both setups missed 28 tasks. For at least seven of them the task itself is part of the reason, for example because the test demands something the description does not mention. I looked into that myself, only after the result, and it does not change the scoring.

## The pilot

Before this, the same step ran on 20 other tasks. It reached 13 instead of 8 secure solutions, won five and lost none, at a 38 % higher price. That was too little for proof (p = 0.06), so the 80 new tasks followed. The 20 are not counted above.

---

Data: [`security-step-80.csv`](../data/security-step-80.csv), pilot [`security-step.csv`](../data/security-step.csv), recomputed by [`evaluate.py`](../scripts/evaluate.py) · [How I tested, and what the setups contain](../docs/method.md) · Next: [What else does a change break?](what-changes-break.md)
