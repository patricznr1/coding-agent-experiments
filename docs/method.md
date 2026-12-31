<p align="right"><b>English</b> · <a href="method.de.md">Deutsch</a></p>

[← All experiments](../README.md)

# How I tested

- **Same conditions.** Every setup got the same model, the same task and the same limits, each time in a fresh environment. The model was Claude Opus 5.6 unless noted.
- **Hidden tests decide.** The agent does not see the tests that count.
- **Plan first.** Tasks, measures and the reading of the result were fixed before the first run. Where I looked at something afterwards, it says so.
- **Blind judge.** Where code was graded, the judge did not know which setup had written it. The judge is a Claude model too, so I treat grades as a side note.
- **Prices** are list prices calculated from tokens.

## The test setups

| Setup | What the agent is given |
|---|---|
| **Plain** | nothing, just Claude Code |
| **Rules** | written rules, hooks that check and stop commands, plus agents and skills |
| **Rules + plugins** | the same, plus plugins and connected services |
| **ECC** | the public collection [ECC](https://github.com/affaan-m/ECC) 2.2.3 with its plugin |

I put together the rules in "Rules" and "Rules + plugins" myself, and my project [RuleBolt](https://github.com/patricznr1/rulebolt) grew out of them. So I am also comparing work of my own here.
In the two large comparisons "Rules" ran without plugins, while ECC ran with its own. Those two results therefore say nothing about "Rules + plugins".

## What is not measured

- **Whether rules and hooks prevent damage.** Stopping dangerous commands and protecting secrets is what they are for, and none of the comparisons tested it.
- **Long work** over many sessions, large projects, other languages than Python, and working together with a person.
- **Whether a setup is better that loads only what is used.** That is the next experiment.
