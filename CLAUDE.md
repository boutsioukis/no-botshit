# CLAUDE.md — no-botshit

## What this is

One skill. Two behaviors: council reasoning (internal) + caveman output (external).

Single source of truth: `skills/no-botshit/SKILL.md`. Root `SKILL.md` is a mirror — keep them in sync manually.

---

## File layout

```
no-botshit/
├── README.md                  # Product pitch — most important file
├── SKILL.md                   # Root mirror (easy copy-paste for users)
├── CLAUDE.md                  # This file
├── CONTRIBUTING.md            # Contribution guide
├── LICENSE                    # MIT
├── install.sh                 # Bash installer shim
├── benchmarks/                # Real output-token harness (no committed results)
│   ├── run.py
│   ├── prompts.txt
│   └── README.md
└── skills/
    └── no-botshit/
        └── SKILL.md           # Source of truth — edit only here
```

---

## Rules for README changes

- Before/After examples stay first. That's the pitch.
- Preserve caveman voice. "Big brain. Small mouth." is intentional.
- Token math section must stay accurate. Don't invent numbers. The ~65% figure belongs to caveman's benchmark and must stay attributed to them — never restate it as ours. Our numbers come only from `benchmarks/run.py`.
- Be honest that the council ADDS thinking tokens. no-botshit is not a universal token saver.
- claude.ai needs Extended Thinking toggled on (model picker) for the council to stay out of the answer. `ultrathink`/`effort:` are Claude-Code-only. Keep install instructions in sync with this.
- Install instructions must be tested before merge.
- Paper citations must link to real papers and name the author (arXiv 2604.00025 = MD Azizul Hakim).

---

## Rules for SKILL.md changes

- Edit `skills/no-botshit/SKILL.md` — single source of truth.
- Sync root `SKILL.md` after every change.
- `ultrathink` keyword must stay — it triggers extended thinking for the council stages.
- `effort: high` frontmatter must stay — council deliberation needs it.
- Auto-clarity exception block must stay — safety before style.
- Test: after changes, verify council stages still run silently (not echoed in output).

---

## Key invariants

- Council stages never appear in output. If they do, skill is broken.
- Caveman applies to prose, never to code/error strings/API names.
- Auto-clarity fires for: security warnings, destructive ops, ambiguous multi-step sequences.
- "stop" / "normal mode" → skill deactivates.

---

## Installing locally for dev

```bash
# Personal skill (all projects)
mkdir -p ~/.claude/skills/no-botshit
cp skills/no-botshit/SKILL.md ~/.claude/skills/no-botshit/SKILL.md

# Test: open Claude Code, ask a question — output should be terse
```
