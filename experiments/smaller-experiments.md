<p align="right"><b>English</b> · <a href="smaller-experiments.de.md">Deutsch</a></p>

[← All experiments](../README.md)

# Smaller experiments

| Question | Result | Limits |
|---|---|---|
| **Does [Open Code Review](https://github.com/alibaba/open-code-review) find more bugs?** 8 pull requests with 15 known bugs | 7 found and 2 in part, the same model without the tool 9. Six bugs were missed by both. 14 % more tokens. | One run each. Its own review agent was not used, only the mode that hands the review to Claude. |
| **How many random cases does a property test need?** 7 planted errors, Hypothesis | 100 cases: 12 of 21 runs found the error. 5,000 cases: 7 of 7, in under a second. | Short inputs, which make it easier for chance. |
| **Do CrossHair and Nagini find more?** They search for or prove errors mathematically | CrossHair found 5 of the 7. It also found two real bugs in the code under test, but so did Hypothesis alone. Nagini proved a rebuilt core, but cannot read code that walks through text character by character. | 30 seconds of computing time per case. |
| **Can the cost of a task be predicted?** 6 work packages, an estimating script | Far off: the actual price was 4 % of the estimate (median), the working time 55 %. All 153 acceptance tests passed at the first attempt. | One package has no price and is not counted. |

---

[How I tested, and what the setups contain](../docs/method.md)
