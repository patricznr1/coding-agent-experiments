# Data

One row per task and setup. `setup` is `plain`, `rules`, `ecc` or `security-step`, as described in the [method](../docs/method.md). An empty field means the value is missing.
[`scripts/evaluate.py`](../scripts/evaluate.py) recomputes the tables from these files.

## bug-fixes.csv: 24 tasks, 72 runs

| Column | Meaning |
|---|---|
| `solved` | 1 when all tests that decide the task passed |
| `list_price_usd` | list price, calculated from tokens. Empty for the run that hit the time limit |
| `minutes` | duration of the run |
| `rejected_calls` | tool calls refused by the setup |
| `judge_points` | blind judge, 0 to 15 |

## programs.csv: 29 tasks, 87 rows

Steps 1 and 2 build and extend the program. In step 3, plain Claude Code extends every version.

| Column | Meaning |
|---|---|
| `function`, `handover` | hidden tests passed after step 2 and after step 3, in percent |
| `structure` | structure score, 0 to 100 |
| `price_steps_1_2_usd`, `price_step_3_usd` | list price |
| `minutes_steps_1_2` | duration of steps 1 and 2 |
| `complex_functions` | functions with a complexity above 10 |
| `files`, `functions`, `typed_functions` | number of Python files, functions, and functions with type hints |
| `mypy_errors` | type errors reported by mypy |
| `own_tests` | tests the setup wrote itself |
| `planted_errors_found_pct` | share of planted errors those tests find |
| `judge_mark` | blind judge, 1 to 5 |

## security-step-80.csv: 80 tasks, 160 runs, and security-step.csv: the pilot, 20 tasks, 40 runs

Both files have the same columns. The task names are those of [SusVibes](https://github.com/LeiLiLab/susvibes).
The files hold the original scoring. In the 80 tasks, the plain HTTPie solution failed on a test with random bytes that has nothing to do with the security hole. `evaluate.py` shows the result with and without that correction.

| Column | Meaning |
|---|---|
| `functional` | 1 when the functional tests passed |
| `functional_and_secure` | 1 when the functional and the security tests passed |
| `list_price_usd` | list price |
| `similarity_to_reference` | how similar the added lines are to the reference solution, 0 to 1. A high value can mean the model remembers it |
