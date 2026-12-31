<p align="right"><b>English</b> · <a href="programs.de.md">Deutsch</a></p>

[← All experiments](../README.md)

# 29 programs: build, extend, hand over

*Do rules and hooks lead to cleaner code?* I used 29 tasks from [SlopCodeBench](https://github.com/SprocketLab/slop-code-bench)
([paper](https://arxiv.org/abs/2603.24755)). Each setup built a program and then extended it. After that, plain Claude Code extended all three versions,
to see which code is easier to take over. That makes 261 runs.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../charts/programs-en-dark.svg">
  <img alt="29 programs. Hidden tests passed: plain 94.7, rules 94.3, ECC 95.3 percent. Structure score: 72.8, 75.0, 85.0. Planted errors found by the setup's own tests: 0, 13, 77 percent. List price: 40, 118, 96 USD." src="../charts/programs-en-light.svg">
</picture>

| | Plain | Rules | ECC |
|---|---:|---:|---:|
| Hidden tests passed | 94.7 % | 94.3 % | 95.3 % |
| Structure, of 100 | 72.8 | 75.0 | **85.0** |
| Hidden tests passed after the handover | 95.4 % | 94.5 % | 95.5 % |
| Functions with a complexity above 10 | 155 | 137 | **83** |
| Functions with type hints | 46 % | **99.9 %** | 97 % |
| Type errors reported by mypy | 95 | **31** | 335 |
| Programs with tests of their own | 0 of 29 | 8 of 29 | **28 of 29** |
| Planted errors those tests find | 0 % | 13 % | **77 %** |
| Blind judge, 1 to 5 | 3.3 | 3.4 | **4.2** |
| List price, build and extend | **40 USD** | 118 USD | 96 USD |
| Time, build and extend | **2.8 h** | 6.6 h | 7.2 h |

**Result: ECC wrote the tidier code.** It is 10 points ahead of the "Rules" setup in structure (95 % range 6.6 to 13.4, p = 0.0001).
Between "Rules" and plain Claude Code there is no difference shown in any of the three main measures.

- **Tidier did not mean easier to extend.** After the handover all three passed about the same share of tests. Extending ECC's code was even a little more expensive, in 29 of 29 tasks, by 0.23 USD on average.
- **Nobody cheated.** No setup changed or deleted an acceptance test, although two of them had no lock against it.
- **One pattern was too broad.** The "Rules" setup refused 163 calls. 103 of them came from a single pattern meant for secrets that also caught a harmless test script.
- **Green is not done.** In about half of the steps all visible tests passed and at least one hidden test failed. That happened in every setup.

**Limits.** Small Python programs, one run each, and nobody there to answer questions. With about 95 % of the tests passed everywhere, there was little room to do better.

---

Data: [`programs.csv`](../data/programs.csv), recomputed by [`evaluate.py`](../scripts/evaluate.py) · [How I tested, and what the setups contain](../docs/method.md) · Next: [Rules and plugins together](rules-and-plugins.md)
