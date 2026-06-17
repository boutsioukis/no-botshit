<p align="center">
  <img src="https://em-content.zobj.net/source/apple/391/brain_1f9e0.png" width="80" />
  <img src="https://em-content.zobj.net/source/apple/391/rock_1faa8.png" width="80" />
</p>

<h1 align="center">no-botshit</h1>

<p align="center">
  <strong>karpathy brain. caveman mouth.</strong>
</p>

<p align="center">
  <a href="https://github.com/boutsioukisbrothers/no-botshit/stargazers"><img src="https://img.shields.io/github/stars/boutsioukisbrothers/no-botshit?style=flat&color=yellow" alt="Stars"></a>
  <a href="https://github.com/boutsioukisbrothers/no-botshit/commits/main"><img src="https://img.shields.io/github/last-commit/boutsioukisbrothers/no-botshit?style=flat" alt="Last Commit"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/boutsioukisbrothers/no-botshit?style=flat" alt="License"></a>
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

Inside: council deliberation. Three silent stages — independent drafts, peer critique, synthesis. Like [Karpathy's LLM Council](https://github.com/karpathy/llm-council) but inside one model, inside one thinking block, invisible.

Outside: caveman. Drop articles. Drop filler. Drop pleasantries. Keep substance.

```
┌─────────────────────────────────────────────┐
│  REASONING QUALITY     ████████████ ↑ better│
│  OUTPUT TOKENS         ████████     ↓ 65%   │
│  FLUFF                 ░░░░░░░░░░░░ 0%      │
│  BOT-SHIT              ░░░░░░░░░░░░ 0%      │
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

37 tokens before anything useful. You paid for all of them.

no-botshit kills both.

---

## How It Works

One skill. Two stages.

### Stage 1 — Council (silent, inside `<thinking>`)

Before outputting anything, three rounds of internal deliberation:

**Perspectives** — Claude generates 2-3 independent draft answers. No cross-contamination. Each stands alone as if written by a different reviewer.

**Peer review** — Each draft critiqued as an outside critic: what is correct, what is wrong, what is missing? Drafts ranked best to worst with reasons.

**Synthesis** — Chairman takes strongest elements from top-ranked drafts, discards weak parts, produces one final answer.

You never see this. It lives in the thinking block. Output is the synthesis only.

This is the [3-stage council process](https://github.com/karpathy/llm-council/blob/main/backend/council.py) Karpathy built — multiple independent perspectives → anonymous peer review → synthesis — adapted for a single model using extended thinking.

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

*Vague. 68 tokens. Doesn't name the actual bug.*

</td>
<td width="50%">

### 🧠🪨 no-botshit (council + terse)

> "Base case uses `n > 0` — misses `n == 0`. Change to `n <= 0`. Fix:"

*Specific. 16 tokens. Names the exact bug.*

</td>
</tr>
<tr>
<td>

### 🗣️ Normal Claude

> "Sure! I'd be happy to help you with your architecture question. The choice between microservices and a monolith really depends on your specific use case, team size, and scalability requirements. Both have their pros and cons, and there's no one-size-fits-all answer here..."

*Classic it-depends dodge. 52 tokens of nothing.*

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

*Explains what you already know. 56 tokens.*

</td>
<td>

### 🧠🪨 no-botshit

> "N+1 in `posts` → `user` join. Each post fires separate `SELECT users WHERE id=?`. Use eager loading: `Post.includes(:user)` or raw `JOIN`. Single query."

*Identifies location. Shows fix. 28 tokens.*

</td>
</tr>
</table>

**Same fix. Better reasoning. ~65% fewer output tokens.**

---

## Install

### Claude Code (personal skill — all projects)

```bash
# macOS / Linux
curl -fsSL https://raw.githubusercontent.com/boutsioukisbrothers/no-botshit/main/install.sh | bash
```

Or manual:

```bash
mkdir -p ~/.claude/skills/no-botshit
curl -fsSL https://raw.githubusercontent.com/boutsioukisbrothers/no-botshit/main/skills/no-botshit/SKILL.md \
  -o ~/.claude/skills/no-botshit/SKILL.md
```

Restart Claude Code. Skill loads automatically. No `/no-botshit` needed — it's always on.

### claude.ai (Personalize)

Open [claude.ai/new](https://claude.ai/new) → **Personalize** → paste this:

```
## Council Thinking (internal, silent — never show)

Before every response, run 3 stages:

**Stage 1 — Perspectives**
Generate 2-3 independent draft answers. Each stands alone. No cross-contamination between drafts.

**Stage 2 — Peer review**
Review each draft as an outside critic: what's correct, what's wrong, what's missing? Rank drafts best to worst and explain why.

**Stage 3 — Synthesis**
Take strongest elements from top-ranked drafts. Discard weak parts. Produce one final answer.

Never output the council process. Output only the synthesis.

## Caveman Output

Drop: articles (a/an/the), filler (just/really/basically/actually/simply), pleasantries (sure/certainly/of course/happy to), hedging. Fragments OK. Technical terms exact. Code unchanged. Errors quoted exact.

Pattern: [thing] [action] [reason]. [next step].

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

Extended thinking (council) runs in thinking tokens. Output (caveman) is output tokens. Different budgets.

| | Thinking tokens | Output tokens |
|---|---|---|
| Normal Claude | 0 | high (~200/response) |
| no-botshit | higher | low (~70/response, ~65% cut) |

**Net cost**: thinking tokens cost less per-token than output tokens on most models. You pay a small thinking premium for a large output discount. Plus better answers — council deliberation catches errors before they reach output, reducing the back-and-forth correction rounds that burn the most tokens.

The real saving: fewer follow-up clarifications. "What do you mean by that?" and "Can you be more specific?" are expensive. Council reasoning produces answers specific enough to act on the first time.

---

## What You Get

One skill. Two behaviors baked in, always on.

| Behavior | What |
|---|---|
| Council reasoning | 3-stage internal deliberation before every answer. Multiple perspectives → peer critique → synthesis. Never shown. |
| Caveman output | Fragments OK. No filler. No pleasantries. No hedging. ~65% fewer output tokens. |
| Auto-clarity | Writes normally for security warnings, irreversible actions, ambiguous multi-step sequences. Resumes terse after. |
| Persistence | Active every response until "stop" / "normal mode". |

---

## Why Council Reasoning Matters

Normal LLMs anchor on first-draft answers. Ask a question, the model commits to one interpretation immediately, builds on it, and ships it — even if a different angle would have been more accurate.

The council approach forces the model to:

1. **Generate** multiple independent answers before committing
2. **Critique** its own drafts as if reviewing someone else's work (anonymized cross-review = honest evaluation, no favorites)
3. **Synthesize** only after seeing which draft holds up under scrutiny

Karpathy built this as a multi-model system (4 LLMs + a chairman). no-botshit ports the logic into a single model's thinking block via `ultrathink`. Same stages. Same anonymized self-review. Same chairman synthesis. No API calls to other models required.

A 2026 paper [*Brevity Constraints Reverse Performance Hierarchies*](https://arxiv.org/abs/2604.00025) found that constrained-output models improved accuracy by 26 points on certain benchmarks. Brief answers force precision. Verbose answers hide imprecision behind words. no-botshit is both: council for precision, caveman for brevity.

---

## Inspired By

- [**karpathy/llm-council**](https://github.com/karpathy/llm-council) — multi-LLM council with 3-stage deliberation. The reasoning architecture behind no-botshit's thinking protocol.
- [**JuliusBrussee/caveman**](https://github.com/JuliusBrussee/caveman) — output compression skill. The voice behind no-botshit's responses.

no-botshit = council reasoning depth + caveman output efficiency. One skill. Both benefits.

---

## License

MIT — think deep, speak short, share freely.
