<p align="right"><b>English</b> · <a href="README.de.md">Deutsch</a></p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="charts/banner-en-dark.svg">
  <img alt="What really helps a coding agent? Measured experiments with Claude Code." src="charts/banner-en-light.svg">
</picture>

<p align="center">
  <a href="https://github.com/patricznr1/coding-agent-experiments/actions/workflows/check.yml"><img alt="Check" src="https://github.com/patricznr1/coding-agent-experiments/actions/workflows/check.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-B27A12"></a>
  <img alt="Claude Code" src="https://img.shields.io/badge/agent-Claude%20Code-39424F">
  <a href="data"><img alt="Open data" src="https://img.shields.io/badge/data-CSV-39424F"></a>
</p>

Rules, hooks, plugins, review tools: there is plenty you can add to a coding agent. What does it change, and what does it cost?
I designed and ran a series of experiments with [Claude Code](https://code.claude.com/docs/en/overview) to find out.
Tasks and evaluation were fixed before each comparison, and results without a measurable difference are here too.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="charts/results-en-dark.svg">
  <img alt="6 of 6 runs avoided a mistake with one rule, without it 0 of 6. 8 of 9 past knock-on failures were reported by comparing before and after a change, by the existing tests alone 2 of 9. 49 of 80 solutions were secure with a security step, without it 38 of 80, at a 58 % higher price. A whole setup costs 1.4 to 3 times the price without solving more tasks." src="charts/results-en-light.svg">
</picture>

**The short version:** the model already writes working code on its own. Whole setups did not make it more correct, but some made it tidier or better tested, and all of them cost more.
Without help, the code was secure in fewer than half of the tasks tested, all of which invite a security hole.
What paid off was adding something exactly where the model goes wrong without it.

## All experiments

### What helped

| Experiment | Result | What I do with it |
|---|---|---|
| **[A rule for a mistake the model really makes](experiments/single-rule.md)**<br><sub>12 runs on the task that decides</sub> | Avoided in 6 of 6 runs, without the rule in 0 of 6. Where the model gets it right anyway, no benefit shown. | No rule without a case that fails |
| **[A security step with attack tests](experiments/security-step.md)**<br><sub>80 tasks, 160 runs</sub> | 49 instead of 38 of 80 solutions secure, 58 % more expensive | Use it where code handles input from outside |
| **[Checking after a change what depends on it](experiments/what-changes-break.md)**<br><sub>9 past failures, 24 ordinary changes</sub> | 8 of 9 failures reported, 3 of 24 ordinary changes blocked for no reason | Becomes part of the workflow |
| **[Looking for the same bug elsewhere](experiments/what-changes-break.md)**<br><sub>10 fixes</sub> | Found in 9 of 10 cases, about 1 USD per search | Keep measuring in daily work |
| **[Playing through two calls at once and crashes](experiments/concurrency-and-crashes.md)**<br><sub>1 application, 320 orders, 66 crashes</sub> | Found the known bug, silent after the fix | Use it for code that writes to databases |
| **[More random test cases](experiments/smaller-experiments.md)**<br><sub>7 planted errors</sub> | 5,000 instead of 100 found every planted error | Use it for functions that calculate |

### What whole setups change

| Experiment | Result | What I do with it |
|---|---|---|
| **[29 programs: build, extend, hand over](experiments/programs.md)**<br><sub>261 runs</sub> | ECC wrote tidier code with far more tests, at 2.4 times the price | Useful when the code has to live long |
| **[24 real bug fixes](experiments/bug-fixes.md)**<br><sub>72 runs</sub> | All setups solved the same 5, with rules 63 % more expensive | Not for small, clear fixes |
| **[Rules and plugins together](experiments/rules-and-plugins.md)**<br><sub>2 small programs, 1 existing project</sub> | All hidden tests passed, as without them, at 2.3 to 3 times the price | Load only what is used |
| **[Full, slim or nothing at all](experiments/full-slim-plain.md)**<br><sub>7 runs</sub> | With rules + plugins the app got protection nobody had asked for, in 3 of 3 runs | Keep the security part |
| **[Code from real projects](experiments/real-projects.md)**<br><sub>8 projects next to 11 well-known ones</sub> | Built with rules + plugins: level with the well-known ones or ahead, in the measures shown | Keep measuring structure and tests |

### What I learned about guards and tools

| Experiment | Result | What I do with it |
|---|---|---|
| **[Stopping everything that looks risky](experiments/false-alarms.md)**<br><sub>1,072 stops</sub> | 43 to 49 % of the stops were needless | Three answers: stop, ask, warn |
| **[Deny patterns and hooks in Claude Code](experiments/deny-patterns.md)**<br><sub>19 cases, repeatable</sub> | `rm -fr` gets past a rule for `rm -rf` | Take commands apart, block on failure |
| **[Collecting other spellings for the same rule](experiments/deny-patterns.md#how-many-spellings-does-a-rule-catch)**<br><sub>407 spellings, 18 rules</sub> | 229 instead of 168 stopped, no new false alarm on 106 judged stops | Test every rule with other spellings |
| **[A call graph to find missed places](experiments/what-changes-break.md)**<br><sub>11 fixes</sub> | Named 2 of 11 | Not adopted for this |
| **[An extra review tool](experiments/smaller-experiments.md)**<br><sub>8 pull requests, 15 known bugs</sub> | Found no more bugs than the same model without it | Not adopted |

## The cost compared

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="charts/price-en-dark.svg">
  <img alt="What the extras cost: list price compared with plain Claude Code. 24 bug fixes: rules 1.6 times, ECC 1.4 times. 29 programs: 2.9 and 2.4 times. Two small programs: rules + plugins 3.0 times, ECC 2.5 times. Existing project: 2.3 and 1.4 times." src="charts/price-en-light.svg">
</picture>

## How I tested

Every setup got the same model, the same task and the same limits, in a fresh environment. Hidden tests decide, and each page names the limits of its experiment.
Some of the setups are my own work, and I say where. [Method, setups and what is not measured](docs/method.md)

## Check it yourself

```bash
git clone https://github.com/patricznr1/coding-agent-experiments
cd coding-agent-experiments
python scripts/evaluate.py     # recomputes three experiments from the data
python scripts/guards.py       # repeats the deny patterns, needs Claude Code
```

No packages and no account needed. The [data](data) covers the bug fixes, the programs and the security step. The other experiments contain private code or logs, so they come without raw data.

## Coming next

- A setup that loads only what is used

New results are added continuously, see the [changelog](CHANGELOG.md).
Found a mistake, or measured something different? [Open an issue](https://github.com/patricznr1/coding-agent-experiments/issues/new/choose).

## License

[MIT](LICENSE). To cite this work, use "Cite this repository" at the top right of the page.
