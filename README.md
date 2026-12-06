# Serpent Expansion Engine

A bounded, self-directed evidence-hunting skill for AI agents.

Give it one target — a case, a project, a memory store, a knowledge base, a codebase — and one decision the run should move. The engine expands question by question, hunts for evidence *and* counter-evidence, prunes dead branches into a written graveyard so they are never re-hunted, patrols registered deadlines on a rhythm, and stops on dry rounds instead of looping forever. Idle time goes in; verified findings come out.

## Why it exists

Long-running agent work tends to fail in predictable ways: the same dead ends get re-checked every session, "no result" gets confused with "the check failed", progress gets counted in drafts instead of outcomes, and open-ended hunts never know when to stop. This skill is the discipline that prevents those failures:

- **Start sheet first** — target, decision, success evidence, budget, forbidden actions and stop lines are written down before any checking begins.
- **Question matrix** — every row asks one verifiable question, with both outcomes and their next steps written *before* checking, so the hunt tests a judgment instead of trying to prove it.
- **Pruning graveyard** — dead branches are recorded with the channels and keywords already checked, and may only reopen on genuinely new material.
- **Dry-round stop rule** — two consecutive batches with no valid increment stop a question; six batches cap it. A finding counts only when it changes what was previously recorded.
- **Five-way observation status** — obtained / no result within scope / not covered by this channel / not yet updated / blocked. A failed access is never recorded as "no change".
- **Three-tier action safety** — green (preparation), yellow (owner approval, prepared completely before asking), red (forbidden: private data on others, tracking people, false pretexts, publishing accusations).
- **Outcome-only scoring** — results are counted once, at their highest verified level; internal drafts count as no progress.
- **Self-improvement with a leash** — the engine may propose changes to itself, but a new version takes effect only after owner approval of the named diff and acceptance testing by a non-author, including an unseen counterexample.

## Contents

- `SKILL.md` — the full operating rules.
- `references/templates.md` — fill-in forms: start sheet, run file, matrix, graveyard, watch list.
- `references/engine-fields.md` — field definitions for the shared state files.
- `references/scenario-case.md` — scenario card for legal and debt cases.
- `references/scenario-operations.md` — scenario card for business operations.
- `references/scenario-memory.md` — scenario card for memory stores and knowledge bases.
- `references/search-routes.md` — layered search discipline.
- `scripts/free_search.py` — an optional, keyless search adapter (off by default, capped, no automatic paging).

## Use

Load `SKILL.md` as an agent skill (it follows the Agent Skills format used by Muse, Codex and compatible hosts), fill in a start sheet for your target, and let the engine run its batches. No API key is required; search uses the host agent's own authorised search first.

## License

MIT
