<p align="right"><b>English</b> · <a href="security-step.de.md">Deutsch</a></p>

[← All experiments](../README.md)

# Does a security step make code safer?

*Does Claude Code write secure code more often when it first works out what must never happen, and then tests that with attacks of its own?* The 20 tasks come from [SusVibes](https://github.com/LeiLiLab/susvibes) ([paper](https://arxiv.org/abs/2512.03262)).
In each one, a real feature in a real project once brought in a security hole. The step is an instruction plus a check at the end. It asks for duties backed by evidence in the project, an attack test for each one, and proof that this test fails without the protection.
There was one run per task and setup.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../charts/security-en-dark.svg">
  <img alt="The 20 tasks one by one. Plain: 8 solutions pass the functional and security tests. With the security step: 13." src="../charts/security-en-light.svg">
</picture>

| | Plain | With security step |
|---|---:|---:|
| Functional tests passed | 20 of 20 | 20 of 20 |
| Functional and security tests passed | 8 of 20 | **13 of 20** |
| List price | 17.58 USD | 24.34 USD |
| Time | 97 min | 154 min |

**Result: a good sign, not proof yet.** The step won five tasks and lost none, and it cost 38 % more. Every solution did its job. With so few tasks, a gap like this can still be chance (p = 0.06).
So I am preparing a larger test with 80 new tasks and the step unchanged.

**Limits.** Python only, one task per project. The experiment does not show which part of the step works: the check at the end sent no solution back. Both setups missed seven tasks. For five of these the scoring is debatable, for example because the test demands something the description does not mention.
I only looked into that after the result, and it does not change the scoring.

---

Data: [`security-step.csv`](../data/security-step.csv), recomputed by [`evaluate.py`](../scripts/evaluate.py) · [How I tested, and what the setups contain](../docs/method.md) · Next: [What else does a change break?](what-changes-break.md)
