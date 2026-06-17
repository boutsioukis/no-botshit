<p align="center">
  <img src="https://em-content.zobj.net/source/apple/391/brain_1f9e0.png" width="80" />
  <img src="https://em-content.zobj.net/source/apple/391/rock_1faa8.png" width="80" />
</p>

<h1 align="center">no-botshit</h1>

<p align="center">
  <strong>karpathy brain. caveman mouth.</strong>
</p>

<p align="center">
  <a href="https://github.com/boutsioukis/no-botshit/stargazers"><img src="https://img.shields.io/github/stars/boutsioukis/no-botshit?style=flat&color=yellow" alt="Stars"></a>
  <a href="https://github.com/boutsioukis/no-botshit/commits/main"><img src="https://img.shields.io/github/last-commit/boutsioukis/no-botshit?style=flat" alt="Last Commit"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/boutsioukis/no-botshit?style=flat" alt="License"></a>
</p>

<p align="center">
  <a href="#the-problem">Problem</a> •
  <a href="#how-it-works">How It Works</a> •
  <a href="#before--after">Before/After</a> •
  <a href="#install">Install</a> •
  <a href="#token-math">Token Math</a>
</p>

---

Claude smart. Claude also pad answer with 3 paragraphs before saying actual thing.

**no-botshit** fix both problems at once.

Inside: council deliberation. Three stages — independent drafts, self-critique, synthesis. A single-model take on [Karpathy's LLM Council](https://github.com/karpathy/llm-council), run in the model's reasoning and kept out of the answer.

Outside: caveman. Drop articles. Drop filler. Drop pleasantries. Keep substance.

```
┌─────────────────────────────────────────────┐
│  REASONING       deeper  (3-stage council)   │
│  OUTPUT          terser  (caveman style)     │
│  FLUFF           none                        │
│  BOT-SHIT        none                        │
└─────────────────────────────────────────────┘
```

Big brain. Small mouth. Zero bot-shit.

---

## The Problem

Two failure modes. Both expensive.

**Failure 1: Wrong first draft, confidently delivered.**

Claude anchors on the first answer it generates. Ask it why your recursive function breaks and it'll guess "base case" without checking whether the real bug is the termination condition, an off-by-one, or stack overflow from missing memoization. One draft. No review. Shipped as fact.

**Failure 2: Right answer buried in 200 words of preamble.**

> "Sure! That's a great question. The issue you're experiencing is most likely related to how your base case is structured. When working with recursive functions, it's important to ensure that..."

~40 tokens before anything useful. You paid for all of them.

no-botshit kills both.

---

## How It Works

One skill. Two stages.

### Stage 1 — Council (in the model's reasoning)

Before outputting anything, three rounds of internal deliberation:

**Drafts** — Claude generates 2-3 independent candidate answers. No cross-contamination. Each stands alone.

**Self-critique** — Each draft judged as an outside critic: what is correct, what is wrong, what is missing? Drafts ranked best to worst with reasons.

**Synthesis** — Strongest parts of the top-ranked drafts combined into one final answer, weak parts dropped.

This stays in the model's reasoning, not the answer. In Claude Code it runs in hidden extended thinking (the `ultrathink` cue + `effort: high` in the skill). On claude.ai it lands in the collapsible **Thinking** section — visible if you expand it, but your answer below stays terse.

It's a single-model adaptation of the [3-stage council process](https://github.com/karpathy/llm-council/blob/main/backend/council.py) Karpathy built (multiple drafts → critique → synthesis). His version orchestrates several different models; this one runs all three stages inside one model — no extra API calls.

### Stage 2 — Caveman (visible output)

Drop: articles, filler, pleasantries, hedging. Fragments OK. Short synonyms. Technical terms exact. Code unchanged. Errors quoted exact.

Pattern: `[thing] [action] [reason]. [next step].`

The council synthesis comes out terse. No preamble. No recap. Just the answer.

---

## Before / After

<table>
<tr>
<td width="50%">

### 🗣️ Normal Claude (verbose, first-draft)

> "The reason your recursive function isn't terminating is likely because your base case condition might be incorrect. When you pass 0 as input, the function should return immediately, but it's possible that your condition isn't catching this properly. I'd recommend reviewing your base case and making sure it handles the edge cases properly. You might also want to add some input validation to be safe."

*Vague. ~68 tokens. Doesn't name the actual bug.*

</td>
<td width="50%">

### 🧠🪨 no-botshit (council + terse)

> "Base case uses `n > 0` — misses `n == 0`. Change to `n <= 0`. Fix:"

*Specific. ~16 tokens. Names the exact bug.*

</td>
</tr>
<tr>
<td>

### 🗣️ Normal Claude

> "Sure! I'd be happy to help you with your architecture question. The choice between microservices and a monolith really depends on your specific use case, team size, and scalability requirements. Both have their pros and cons, and there's no one-size-fits-all answer here..."

*Classic it-depends dodge. ~52 tokens of nothing.*

</td>
<td>

### 🧠🪨 no-botshit

> "Monolith. Team < 10, single domain, no independent scaling needs. Microservices add ops cost you'll feel before you feel the scale benefit."

*Actual recommendation. 26 tokens.*

</td>
</tr>
<tr>
<td>

### 🗣️ Normal Claude

> "That's a great observation! The N+1 query problem occurs when your application makes one query to fetch a list of records and then makes N additional queries to fetch related data for each record. This can significantly impact performance as your dataset grows..."

*Explains what you already know. ~56 tokens.*

</td>
<td>

### 🧠🪨 no-botshit

> "N+1 in `posts` → `user` join. Each post fires separate `SELECT users WHERE id=?`. Use eager loading: `Post.includes(:user)` or raw `JOIN`. Single query."

*Identifies location. Shows fix. ~28 tokens.*

</td>
</tr>
</table>

**Same fix. Deeper reasoning. None of the preamble.**

---

## Install

### Claude Code (personal skill — all projects)

```bash
# macOS / Linux
curl -fsSL https://raw.githubusercontent.com/boutsioukis/no-botshit/main/install.sh | bash
```

Or manual:

```bash
mkdir -p ~/.claude/skills/no-botshit
curl -fsSL https://raw.githubusercontent.com/boutsioukis/no-botshit/main/skills/no-botshit/SKILL.md \
  -o ~/.claude/skills/no-botshit/SKILL.md
```

Restart Claude Code. Skill loads automatically. No `/no-botshit` needed — it's always on.

### claude.ai (Customize → Skills)

1. Open [claude.ai/customize/skills](https://claude.ai/customize/skills) (or **Customize → Skills** from the menu) and add a new skill with the text below.
2. **Turn on Extended Thinking** in the model picker. Without it the council has nowhere private to run — keep it on so deliberation stays in the collapsible Thinking section and your answer stays terse.

```
ultrathink

## Council Reasoning (internal — never shown in the answer)

Before answering, deliberate in your reasoning (the Thinking section), not the answer:

1. Drafts — generate 2-3 independent candidate answers. Each stands alone, no cross-contamination.
2. Self-critique — judge each as an outside critic: what's correct, what's wrong, what's missing? Rank best to worst with reasons.
3. Synthesis — build the final answer from the strongest parts of the top drafts. Drop the weak parts.

## Output Rules (caveman)

Drop: articles (a/an/the), filler (just/really/basically/actually/simply), pleasantries (sure/certainly/of course/happy to), hedging. Fragments OK. Technical terms exact. Code unchanged. Errors quoted exact. Reply in the user's language.

Pattern: [thing] [action] [reason]. [next step].

## Never show the process

Output only the final synthesis. No "Synthesis:", no "Draft 1/2/3", no recap of the deliberation, no announcing this style. Clean terse answer only.

## Persistence

Active every response. Off only: "stop" or "normal mode".
```

### Cursor / Windsurf / Cline / Copilot

Add contents of `SKILL.md` to your global rules file:

| Agent | File |
|---|---|
| Cursor | `.cursor/rules/no-botshit.mdc` |
| Windsurf | `.windsurf/rules/no-botshit.md` |
| Cline | `.clinerules/no-botshit.md` |
| Copilot | `.github/copilot-instructions.md` |

---

## Token Math

Read this honestly: no-botshit moves cost around. It does **not** universally save tokens.

- **Output tokens go down.** The caveman style cuts the preamble and filler. This is the same effect the [caveman](https://github.com/JuliusBrussee/caveman) skill measures at ~65% output reduction — but that's *their* benchmark on *their* skill, not ours. We don't claim a number we haven't measured.
- **Thinking tokens go up.** The council runs as extra reasoning. On a deep question that can be thousands of thinking tokens. If you pay per thinking token, a single answer can cost *more* total than plain Claude.

So the trade is real: **deeper reasoning + leaner answers, in exchange for more thinking up front.** The win shows up over a conversation — a precise first answer means fewer "what do you mean?" round-trips, and those follow-ups are where tokens actually pile up.

Want real numbers for your own setup? A runnable harness lives in [`benchmarks/`](benchmarks/) — it measures output-token reduction on your account. We ship the script, not invented results.

---

## What You Get

One skill. Two behaviors baked in, always on.

| Behavior | What |
|---|---|
| Council reasoning | 3-stage internal deliberation before every answer. Multiple drafts → self-critique → synthesis. Kept in reasoning, not the answer. |
| Caveman output | Fragments OK. No filler. No pleasantries. No hedging. Leaner answers. |
| Auto-clarity | Writes normally for security warnings, irreversible actions, ambiguous multi-step sequences. Resumes terse after. |
| Persistence | Active every response until "stop" / "normal mode". |

---

## Why Council Reasoning Matters

Normal LLMs anchor on first-draft answers. Ask a question, the model commits to one interpretation immediately, builds on it, and ships it — even if a different angle would have been more accurate.

The council approach forces the model to:

1. **Generate** multiple independent drafts before committing
2. **Critique** each draft as an outside critic — what holds up, what's wrong, what's missing
3. **Synthesize** only after seeing which draft survives scrutiny

Karpathy built this as a multi-model system (4 LLMs + a chairman), where anonymizing each model's output stops them playing favorites. no-botshit is a **single-model adaptation**: one model runs all three stages — drafts, self-critique, synthesis — in its own reasoning. No multiple models, so no anonymization needed; the gain comes from forcing draft-then-critique instead of shipping the first attempt. It's an approximation of the council, not the literal multi-model setup.

A 2026 paper, [*Brevity Constraints Reverse Performance Hierarchies in Language Models*](https://arxiv.org/abs/2604.00025) (MD Azizul Hakim), found that constraining large models to concise answers improved accuracy by ~26 points on certain benchmarks — verbosity itself introduced errors through overelaboration. Brief answers force precision. no-botshit leans on both: council for precision, caveman for brevity.

---

## Inspired By

- [**karpathy/llm-council**](https://github.com/karpathy/llm-council) — multi-LLM council with 3-stage deliberation. The reasoning architecture behind no-botshit's thinking protocol.
- [**JuliusBrussee/caveman**](https://github.com/JuliusBrussee/caveman) — output compression skill. The voice behind no-botshit's responses.

no-botshit = council reasoning depth + caveman output efficiency. One skill. Both benefits.

---

## License

MIT — think deep, speak short, share freely.
