# Round 4 plan (December 2026 model refresh)

Date: 2026-12-13. Branch: `claude/model-refresh-2026-12`.

## What ran before, on which models

| round | when | reviewers | models | files |
|---|---|---|---|---|
| 1 | June to July 2026 | Claude, Codex, Gemini (one snippet per call) | Claude most likely Opus 4.8 (not verified); Codex and Gemini CLIs | `runs/full/`, `runs/RESULTS_model_only.md` |
| 1 human | 2026 | human packet only, no scored reviews (H3 reframed) | n/a | `runs/human/PACKET.md` |
| 2 | 2026-06-14 | pre-registration only, no data | n/a | `round2/PRE_REGISTRATION_R2.md` |
| 3 | 2026-11-14 | four Claude tiers, two reviews each, five snippets per call | claude-haiku-5-5, claude-sonnet-5-5, claude-opus-5-5, claude-fable-5-2 | `round3/` |

The current Claude models on 2026-12-13 are the same four ids as round 3. The
round 3 harness ids are therefore not stale and are left as they are. The Codex
and Gemini runners in `harness/` record what ran in round 1 and cannot be run
from here (no keys, no Mac); they are not touched.

## What round 4 adds

A replication of round 3 with five new reviews per tier instead of two, so the
same-tier versus cross-tier comparison gets a review-level interval and a
permutation test, plus a then-versus-now comparison against the July
cross-family rows. Full detail in `PRE_REGISTRATION_R4.md`.

## Phases (one commit each)

1. Tooling, planning simulation, tests, pre-registration and this plan. Pushed
   before any model call.
2. Run the 80 calls (helper subagents), audit transcripts (`audit.py`), ingest
   with `round3/ingest.py --dest round4`, rerun excluded calls once.
3. Analyse with `round4/analyze.py`, write `RESULT.md`.
4. Dated "December 2026 update" section in `docs/index.md` linking to round 3
   and round 4 results; the original findings are not rewritten.

## Commands

```bash
python3 round4/plan_reps.py                       # reps planning, round 3 data only
python3 round4/build_prompts.py --out RUN_DIR     # prompts, helper prompts, manifest
#   one helper per call in RUN_DIR/manifest.json, text from helper_prompts/
python3 round4/audit.py --run RUN_DIR --transcripts DIR   # writes round4/audit.json
python3 round3/ingest.py --run RUN_DIR --dest round4
python3 round4/analyze.py                         # round4/RESULTS.json and RESULTS.md
```
