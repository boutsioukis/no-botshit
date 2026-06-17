# Contributing

One file to edit: `skills/no-botshit/SKILL.md`. That's it.

---

## What you can change

| Change | Where |
|---|---|
| Council stages (number, structure, prompts) | `skills/no-botshit/SKILL.md` |
| Caveman output rules | `skills/no-botshit/SKILL.md` |
| Auto-clarity exceptions | `skills/no-botshit/SKILL.md` |
| README copy / examples | `README.md` |
| Install script | `install.sh` |

After editing `skills/no-botshit/SKILL.md`, also update root `SKILL.md` (mirror for users who copy-paste).

---

## What to test before PR

1. Council stages don't appear in output (silent deliberation only)
2. Output is terse (no "Sure!", no "Great question!", no trailing summaries)
3. Auto-clarity fires for destructive operations and security warnings
4. "stop" / "normal mode" deactivates the skill
5. Install script works: `bash install.sh` → skill appears at `~/.claude/skills/no-botshit/SKILL.md`

---

## PR format

Short. Caveman style fine. Show before/after for any SKILL.md change. One concern per PR.

Conventional Commits for subject line:

```
feat: add wenyan intensity level
fix: council stages leaking into output
docs: update before/after examples
```

---

Small PR. Real test. Good description. Done.
