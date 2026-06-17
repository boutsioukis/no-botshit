#!/usr/bin/env python3
"""Measure no-botshit output-token reduction against plain Claude.

Two arms per prompt:
  - normal : no system prompt
  - nobs   : no-botshit SKILL.md body as the system prompt

Counts the *output* tokens of the visible answer via the API usage field,
so it isolates the caveman compression effect. Extended thinking is left
OFF here on purpose — this measures answer length, not the council's
thinking-token cost (which goes the other way; see the README's Token Math).

Run it yourself. We commit the script, never invented numbers.

    pip install anthropic
    export ANTHROPIC_API_KEY=sk-ant-...
    python benchmarks/run.py
"""

import os
import sys
import pathlib

try:
    from anthropic import Anthropic
except ImportError:
    sys.exit("Need the SDK: pip install anthropic")

MODEL = "claude-sonnet-4-6"
ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL_PATH = ROOT / "skills" / "no-botshit" / "SKILL.md"
PROMPTS_PATH = pathlib.Path(__file__).resolve().parent / "prompts.txt"


def skill_body() -> str:
    """Return the SKILL.md content with YAML frontmatter stripped."""
    text = SKILL_PATH.read_text()
    if text.startswith("---"):
        # drop the frontmatter block between the first two '---' fences
        return text.split("---", 2)[-1].strip()
    return text.strip()


def output_tokens(client: Anthropic, prompt: str, system: str | None) -> int:
    kwargs = {
        "model": MODEL,
        "max_tokens": 1024,
        "messages": [{"role": "user", "content": prompt}],
    }
    if system:
        kwargs["system"] = system
    resp = client.messages.create(**kwargs)
    return resp.usage.output_tokens


def main() -> None:
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        sys.exit("Set ANTHROPIC_API_KEY first.")

    client = Anthropic(api_key=key)
    system = skill_body()
    prompts = [p.strip() for p in PROMPTS_PATH.read_text().splitlines() if p.strip()]

    print(f"{'prompt':<46}{'normal':>8}{'nobs':>8}{'saved':>8}")
    print("-" * 70)

    tot_n = tot_b = 0
    for prompt in prompts:
        n = output_tokens(client, prompt, None)
        b = output_tokens(client, prompt, system)
        tot_n += n
        tot_b += b
        saved = (1 - b / n) * 100 if n else 0
        print(f"{prompt[:45]:<46}{n:>8}{b:>8}{saved:>7.0f}%")

    print("-" * 70)
    saved = (1 - tot_b / tot_n) * 100 if tot_n else 0
    print(f"{'TOTAL':<46}{tot_n:>8}{tot_b:>8}{saved:>7.0f}%")
    print("\nNote: output tokens only. The council's thinking-token cost is "
          "separate and runs the other way — see README Token Math.")


if __name__ == "__main__":
    main()
