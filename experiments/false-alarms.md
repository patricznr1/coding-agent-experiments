<p align="right"><b>English</b> · <a href="false-alarms.de.md">Deutsch</a></p>

[← All experiments](../README.md)

# How often does a guard stop the wrong thing?

*What happens when strict rules stop everything suspicious?* The basis is logs from daily work with such rules. I evaluated them twice:

- **First review:** 349 of 708 stops were needless.
- **Second review, December:** of 364 stops, 158 were needless, 144 justified and 62 unclear.

**Result: between four and five of ten stops were needless.** Every stop costs a detour, and a guard that is wrong this often gets switched off.
So [RuleBolt](https://github.com/patricznr1/rulebolt) has three answers: it stops, asks or warns. On 10,624 commands written by people, [97.6 % ran without a word](https://github.com/patricznr1/rulebolt/blob/main/benchmarks/README.md).

**Limits.** Each stop was judged once, without a second opinion. This shows the direction, not an exact rate.

---

[How I tested, and what the setups contain](../docs/method.md) · Next: [Which protection really stops a command?](deny-patterns.md)
