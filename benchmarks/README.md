# Benchmarks

Honest measurement, run on your own account. We ship the harness; we do not commit invented numbers.

## What it measures

Output-token count of the visible answer, two arms per prompt:

- **normal** — no system prompt
- **nobs** — the `no-botshit` SKILL.md body as the system prompt

This isolates the **caveman compression** effect — how much shorter the answer gets. Extended thinking is intentionally OFF, so this does **not** count the council's thinking-token cost (that runs the other way; see the main [README Token Math](../README.md#token-math)).

So: this benchmark shows the output saving only. Total cost depends on thinking tokens too, which a real council run adds.

## Run it

```bash
pip install anthropic
export ANTHROPIC_API_KEY=sk-ant-...
python benchmarks/run.py
```

Prints a per-prompt table and a total. Edit `prompts.txt` to test your own questions.

## Why no committed results

Token counts depend on model version, prompt set, and date. A number baked into the README would rot and mislead. Run the script, get numbers true for your setup today.
