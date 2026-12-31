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

---

[How I tested, and what the setups contain](../docs/method.md) · Next: [Smaller experiments](smaller-experiments.md)
