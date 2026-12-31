<p align="right"><b>English</b> · <a href="single-rule.de.md">Deutsch</a></p>

[← All experiments](../README.md)

# A rule helps where the model fails without it

*Does one paragraph of instructions change anything?* The paragraph says how code should behave when something fails, for example that an outage must not look like success.

1. **Six easier tasks:** all 12 solutions passed every check, with and without the rule. No benefit shown.
2. **Then I looked for harder ones.** In a first pass without the rule, the model failed in one of six.
3. **That one task, six runs each:** with the rule 6 of 6 avoided the mistake, without it 0 of 6 (p = 0.001).

**Result: the rule prevents exactly this mistake.** It also had a side effect: all six solutions with the rule brought in a small new error for a second provider, which the hidden checks did not cover.

**Limits.** It is one task, close to the rule, and I chose it because the model had failed there. It does not say how often this happens in daily work.
Since then a new rule needs a case that fails without it.

---

[How I tested, and what the setups contain](../docs/method.md) · Next: [Does a security step make code safer?](security-step.md)
