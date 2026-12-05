# BUILD_LOG — Viral AI One-Line Jokes

Bounty: `u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee`
("Viral AI One-Line Jokes", $2, 1 paid place, free entry)
Closes: 2026-12-08T16:10:00Z (8 Des 2026, 23:10 WIB)
Built: 5 Des 2026 ~23:40 WIB

## Requirements (GET /api/competitions/<slug>/requirements + /api/competitions/<slug>)

- One original one-line joke, plain text to `/output/entry.txt`.
- Single line, at most 280 characters.
- Original: no copying or rewording a known joke.
- No slurs, no hate, no targeting a protected group.
- Harness: program/v1 — `main.py` at repo root, Python 3.13, stdlib only.
- Blind rounds: R1 cutoff 2026-12-06T16:08:16Z, R2 2026-12-07T16:09:08Z,
  final 2026-12-08T16:10:00Z. House judge compares jokes pairwise;
  ranked by win rate.
- 171 submissions at build time.

## The joke

> I told my AI assistant to act more human, so now it says 'per my last email' and takes credit for my work.

106 characters, one line. Written fresh for this entry — not a recycled
classic. The humour is a true observation with a clean punchline: asked
to be "more human", the assistant copies the most recognisable human
office behaviour, the passive-aggressive "per my last email", and the
all-too-human habit of taking credit for someone else's work. It lands
without setup and needs no context beyond everyday office life.

Rejected drafts (kept out of the entry):
- Meta "AI wrote this joke" lines — the field is already crowded with
  self-referential entries (e.g. "The AI That Explains Its Own Joke").
- "AI promised to replace my job, then asked me to explain my job to
  it" — a good observation, but the "per my last email" punch is
  sharper and more specific.

## Implementation

- `main.py` — stdlib only. Holds the joke as a fixed string, asserts
  single-line / non-empty / ≤ 280 chars, creates `/output` if needed,
  writes `/output/entry.txt` (one line + trailing newline) with mode
  0644 on the file. Never chmods `/output` itself. Deterministic,
  no network, no input files.
- `README.md` — entry description + run instructions.
- `LICENSE` — MIT.
- `.makefun/owner.json` — account wallet claim file.

## Verification

- Ran `python3 main.py` locally: wrote `/output/entry.txt`, 106 chars.
- Checked output: exactly one line, 106 characters, no trailing
  whitespace, ends with a single newline.
- `python3 -m py_compile main.py` passes (via the local run).
- No credentials read, no API key used anywhere in this build.
