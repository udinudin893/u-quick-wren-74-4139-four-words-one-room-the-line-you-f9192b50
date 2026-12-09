# BUILD-BRIEF — Four Words, One Room: The Line You Said Out Loud

## Chosen entry

> My manager asked who else had seen the email calling the client difficult. "I CC'd the client."

- Quoted line: `"I CC'd the client."` — 18 characters, exactly 4 words.
- Context sentence: 1 sentence, as allowed ("the sentence and at most one sentence of context before it").
- Whole file: 95 characters + trailing newline (96 bytes).
- No names of real people, no company names, no identifying details — only generic roles ("my manager", "the client").

## Why it fits the brief

- **Blurted-out moment:** the manager asks who else saw the insulting email, and the answer escapes before the speaker realises what it admits — the client saw it, because the speaker CC'd them. The horror lands in the same breath as the sentence.
- **Stands alone with names stripped:** "I CC'd the client." needs no names, no company, no setup beyond the one context sentence.
- **Sayable out loud in a room:** it is a plain spoken confession, four words, no jargon beyond the everyday email term CC.
- **Originality:** not a stock phrase — both panel models scored originality 90+ (see below); the comedy comes from the situation, not a recycled idiom.
- **Compression:** the entire disaster (insult email → wrong recipient → career damage) is packed into four words; the word "CC'd" does all the work.

## Panel scores (MODE GAHAR — two models, 0–100 per criterion)

Criteria: Realism (blurted-out realism) / Laugh (instant laugh & relatability) /
Originality / Compression. Mean = average of the four criteria. Cross-model mean =
average of the two models' means.

### Round 1 — 8 candidates

| Cand. | Line | OpenRouter (Nemotron) | Groq (gpt-oss-120b) | Cross-model mean |
|---|---|---|---|---|
| A | "Wait, you're the boss?" | 90/85/70/90 = 84 | 85/70/65/80 = 75 | 79.5 |
| B | "I deleted the backup." | 95/90/60/85 = 83 | 75/80/60/85 = 75 | 79.0 |
| C | "We never tested that." | 90/88/65/88 = 83 | 85/75/55/80 = 74 | 78.5 |
| D | "I never read it." | 88/75/40/85 = 72 | 80/70/50/85 = 71 | 71.5 |
| E | "Sorry, I muted everyone." | 92/90/75/92 = 87 | 90/85/70/90 = 84 | **85.5** |
| F | "I already told everyone." | 90/88/80/88 = 87 | 85/80/60/85 = 78 | 82.5 |
| G | "I printed your salary." | 75/85/85/85 = 83 | 60/85/70/80 = 74 | 78.5 |
| H | "I already quit, technically." | 92/90/85/92 = 90 | 75/75/70/85 = 76 | 83.0 |

Best round-1 mean was 85.5 (E) — at the 85 threshold, so a second round was run to push higher.

### Round 2 — variants + new candidates

| Cand. | Line | OpenRouter | Groq | Cross-model mean |
|---|---|---|---|---|
| E | "Sorry, I muted everyone." | 90/75/60/90 = 79 | 90/80/70/85 = 81.3 | 80.2 |
| E2 | "Oops, I muted everyone." | 90/80/60/90 = 80 | 88/78/65/85 = 79.0 | 79.5 |
| E3 | "Wait, I muted everyone?" | 90/80/65/90 = 81 | 85/70/68/82 = 76.3 | 78.7 |
| I | "Sorry, that's my ringtone." | 90/70/50/85 = 74 | 92/85/78/88 = 85.8 | 79.9 |
| J | "Wait, this isn't HR?" | 95/90/85/95 = 91 | 90/88/80/87 = 86.3 | 88.7 |
| **K** | **"I CC'd the client."** | **95/95/90/100 = 95** | **88/90/92/90 = 90.0** | **92.5** |
| L | "I said that aloud?" | 90/85/70/90 = 84 | 75/70/85/80 = 77.5 | 80.8 |
| M | "Sorry, wrong meeting entirely." | 90/90/80/90 = 88 | 88/80/70/85 = 80.8 | 84.4 |

**Winner: K — "I CC'd the client." — cross-model mean 92.5**, the highest of all 16
candidates and the only one both models scored ≥90. OpenRouter called it
"CC-the-client horror in four flawless words; peak cringe"; Groq called it
"Brilliant email twist, very sharp."

## Deliverable

- `main.py` — Python 3.13, standard library only, writes the entry text to
  `/output/entry.txt` (UTF-8, deterministic, chmod 0644).
- `README.md` — three live make.fun badges, "Run it" section, make.fun footer.
- This brief.
