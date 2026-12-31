<p align="right"><b>English</b> · <a href="deny-patterns.de.md">Deutsch</a></p>

[← All experiments](../README.md)

# Which protection really stops a command?

I let the real Claude Code 2.1.358 try to delete a folder, with a stand-in for the model. You can [repeat it](../scripts/guards.py) without an account.

| Protection | Command or failure | Result |
|---|---|---|
| Deny `Bash(rm -rf *)` | `rm -rf keep`, also inside `bash -c`, `xargs` or after `&&` | stopped |
| | `rm -fr keep`, `rm -r -f keep`, `rm --recursive --force keep` | **got through** |
| Deny `Bash(rm:-rf*)` | `rm -rf keep` | **got through** |
| Deny `Bash(rm *)` | `/bin/rm -rf keep` | stopped |
| A hook | crashes, hangs or prints broken JSON | **got through** |
| A hook with `"onFailure": "block"` | crashes, hangs or prints broken JSON | stopped |
| | prints JSON that is cut off before the closing brace | **got through** |

**Result: a pattern protects against one spelling, and a hook only protects if it also blocks when it fails.**
That a failing hook lets the call through is [documented](https://code.claude.com/docs/en/hooks) and not a bug. RuleBolt takes commands apart and uses `onFailure: block`.

## How many spellings does a rule catch?

*Is it enough to build a rule for the usual spelling?* For 18 rules I collected 407 spellings, most of which express the same thing differently, for example through a variable, another program or a script inside the command. Each one went through the real check.

| | Before | After the revision |
|---|---:|---:|
| Stopped, of 407 | 168 | **229** |
| New false alarms on 106 stops already judged | | 0 |
| Checking time for a short command | 2.3 ms | 2.5 ms |

**Result: collecting other spellings on purpose made the rules measurably tighter.** 61 more spellings are now stopped.

**Limits.** The rest is not a count of gaps: some of the spellings are allowed on purpose. Still, ways around remain, and a list of patterns is never complete. I collected the spellings myself and then improved the rules myself.
The revised version is not in daily use yet.

---

[How I tested, and what the setups contain](../docs/method.md) · Next: [Smaller experiments](smaller-experiments.md)
