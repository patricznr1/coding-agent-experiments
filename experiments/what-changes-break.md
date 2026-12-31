<p align="right"><b>English</b> · <a href="what-changes-break.de.md">Deutsch</a></p>

[← All experiments](../README.md)

# What else does a change break?

*A fix is done. Is the same bug still somewhere else, or is something broken that depends on this place?* I picked out past changes from real projects where exactly that had happened, and measured three methods on them.
Cases and thresholds were fixed before each measurement.

| Method | Measured on | Result | Required beforehand |
|---|---|---:|---:|
| **Call graph:** [CodeGraph](https://github.com/colbymchenry/codegraph) 1.6.0 names callers and impact | 11 fixes that had missed a place | 2 of 11 | at least half |
| **Impact check:** compares type check, tests, app start and interfaces before and after the change, without a model | 9 changes that had broken something depending on them | **8 of 9** | at least 7 |
| **Search by the model:** gets the fix and looks for the same bug in the whole project | 10 fixes where the bug was still in another place | **9 of 10** | at least 5 |

**Result: comparing and searching on purpose helped, the call graph alone did not.**

- **Call graph.** In 7 of 11 cases the same bug sat in a place that is not connected to the first one through calls. A call graph has nothing to name there. A plain text search for the function names found 3 of 11.
- **Impact check.** The existing tests alone would have reported 2 of the 9 failures. Of 24 ordinary changes the check blocked 8: 5 for a real reason and 3 without one, and no more than 3 were allowed. The median run took 6 minutes.
- **Search by the model.** The 10 runs cost 9.92 USD together. The model also reported 29 further places. On reading the code, 27 of them held up.

**Limits.** Few cases from few projects, chosen and classified by me. I knew the 9 failures when I built the impact check. After the first two cases I corrected it once and started the measurement again.
It missed the ninth failure without any hint. In 7 of the 10 search cases I had put the bug back in one place, and in all 10 there was certain to be something to find. Daily work may bring more false leads.

---

[How I tested, and what the setups contain](../docs/method.md) · Next: [What happens with two calls at once, or a crash?](concurrency-and-crashes.md)
