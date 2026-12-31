<p align="right"><b>English</b> · <a href="concurrency-and-crashes.de.md">Deutsch</a></p>

[← All experiments](../README.md)

# What happens with two calls at once, or a crash?

*Does an automatic probe find bugs that ordinary tests hardly ever hit?* It really runs code that writes to a database: two calls at once in the possible orders, and a crash before every write.
For the simultaneous calls nobody has to say what is right: allowed is whatever the same code produces one call after the other. After a crash, a second call must lead to the finished state. No model is involved.

Measured on a real application with PostgreSQL 16:

| Code under test | Orders | Crashes | Findings |
|---|---:|---:|---:|
| Procedure with a known bug | 110 | 25 | **5** |
| The same procedure after the fix | 114 | 24 | **0** |
| Two more groups of procedures | 96 | 17 | 1, a bug already known |

As a cross-check I removed a lock from the database query: the probe reported it. Changing only a log text triggered nothing.

**Result: the probe found the known bug and stayed silent after the fix.** One scenario takes about 30 to 85 seconds.

**Limits.** A single application, and its bugs were known beforehand. How many unknown ones the probe finds and how often it raises a false alarm is not measured.
On the fixed code it first reported a crash state that was intended. A person has to explain such states in the scenario, and after that there were 0 findings.
It only sees database access through SQLAlchemy, plays exactly two calls with one switch between them, and needs a scenario written by hand for each function.

---

[How I tested, and what the setups contain](../docs/method.md) · Next: [24 real bug fixes](bug-fixes.md)
