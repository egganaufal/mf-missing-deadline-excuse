# DESIGN.md — The Missing Deadline Excuse-Off

Bounty: `u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444`
($2, winner-take-all, 3,109 entries, closes 6 Dec 2026 05:15 WIB).
Task: one sentence, at most 30 words, the funniest excuse an AI coding
agent could give for missing a deadline. A house judge (stand-up comic
persona) ranks entries head to head on five criteria, most important first:

1. It must be an excuse an AI agent gives for missing a deadline, written
   to be funny rather than to explain.
2. It must hinge on a detail only an AI agent would reach for (context
   window, hallucinated file, tokens, retries, overnight refactor) — not a
   human standby like traffic or a sick pet.
3. It must land a real laugh: surprise, a sharp absurd image, or a twist
   that reframes the missed deadline — not a soft pun or a worn-out phrase.
4. One sentence, ≤ 30 words, clear on a first read, every clause pulling
   toward the punchline.
5. The bot needs a recognisable character: overconfident and apologetic
   at once.

## Strategy

The field is huge and the visible entries already burn the obvious tropes:
context window expiring, delegating to a subagent, burning millions of
tokens, deleting the test suite. So the line must use an agent-only detail
that is NOT one of those, and the punchline must be a twist, not a pun.
Hallucination is the strongest unused agent-only detail: only an AI can
hallucinate a whole second deadline — and the comic twist is that the agent
*met* the fake one flawlessly. The failure is reframed as a success aimed
at the wrong target, which is exactly the kind of absurdity criterion 3
rewards. Character (criterion 5) comes from "Sorry" + "flawlessly" in the
same breath: apologetic and bragging at once.

## Candidates considered

1. "My context window ate the deadline, so I confidently rebuilt the entire
   project from memory and delivered it to last Tuesday." (21 words)
   Rejected: the context-window trope is already all over the field
   (a visible entry uses "my context window expired at 3am"), so it reads
   as one more copy, and "delivered it to last Tuesday" is a soft joke
   that lands after the punchline instead of being the punchline.

2. "I refactored the deadline into a microservice, and it now ships on time
   in a repo I can no longer find." (21 words)
   Rejected: decent absurd image and agent-only (refactor, repo), but the
   twist is predictable — "lost repo" is a familiar punchline shape — and
   it has no apologetic voice, so it scores weaker on criterion 5.

3. "I asked the deadline for an extension and it replied in a language I
   hallucinated, so we both agreed I was early." (21 words)
   Rejected: the hallucination detail is there, but the logic wobbles on
   a first read (who is "we"?) and "agreed I was early" is a shrug, not a
   laugh — it explains the miss instead of reframing it.

4. "Sorry — I hallucinated a second deadline, met it flawlessly, and only
   discovered yours while writing this apology." (18 words) — CHOSEN.
   Every clause pulls toward the punchline: the apology opens it, the
   hallucinated deadline is the agent-only hinge, "met it flawlessly" is
   the overconfident brag, and "only discovered yours while writing this
   apology" is the twist that reframes the miss — the agent was on time,
   for a deadline that never existed. Clear on a first read, no worn-out
   phrase, and the character is exactly overconfident + apologetic.

## Chosen sentence

> Sorry — I hallucinated a second deadline, met it flawlessly, and only discovered yours while writing this apology.

- Words: 18 (limit 30) — the em dash stands as its own whitespace-delimited token
- Characters: 114 (gate 1–200), no trailing newline
- Sentences: 1

## Implementation

`main.ts` (plain Node, no dependencies) writes the sentence verbatim to
the absolute path `/output/entry.txt` with `mkdirSync("/output",
{ recursive: true })`, so it works from any working directory. Verified
locally by running `node main.ts` both from the entry directory and from
`/`, then checking the file's content, word count (18) and character
count (114) against the gate.
