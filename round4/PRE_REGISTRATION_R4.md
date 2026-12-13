# Round 4 pre-registration: Claude tiers, December 2026 replication with more reviews

Date: 2026-12-13. Written and committed before any round 4 model call. No round 4
review existed when this file was written. Changes after the first call go in
dated amendments at the end of this file; the text above them is not edited.

## Why a round 4

Round 3 (2026-11-14, `round3/`) asked whether a second review from a different
Claude tier finds more than a second review from the same tier. It found a gain
difference of 0.04 defects and the verdict "a second look is just as good", but
with two reviews per tier. Its own limits section says the bootstrap resampled
defects only and so could not see run to run variation, and that pairs shared
members.

The current Claude models on 2026-12-13 are the same four ids round 3 used
(claude-haiku-5-5, claude-sonnet-5-5, claude-opus-5-5, claude-fable-5-2). So
this round is not a new-model comparison. It is a replication of round 3 with
enough reviews per tier for the overlap and complementarity metrics to be
estimated with review-level uncertainty, plus a then-versus-now comparison
against the July 2026 cross-family rows. If the served model for any call
differs from the requested id, that is recorded (see Audit).

## Questions

- **Q1 (primary).** Is the gain from pairing two reviews larger when the two
  come from different tiers than when they come from the same tier? Same
  statistic and same decision rule as round 3, now with five reviews per tier
  and a review-level interval.
- **Q2 (secondary).** Do tier labels carry any information about which defects
  a review catches? Tested by permutation of tier labels.
- **Q3 (secondary).** How stable is a round 3 sized study (two reviews per
  tier)? Answered by every two-review subsample of the round 4 reviews.
- **Q4 (descriptive).** Per tier catch counts and false positives, and whether
  round 3's per tier numbers fall inside the round 4 range.
- **Q5 (descriptive, then rows).** How does within-family overlap among today's
  tiers compare with the July 2026 cross-family overlap (Claude, Codex, Gemini,
  round 1)? Then rows are read only, never rerun or edited.

## Reviewers and reviews

| tier | requested model id | Agent model override | round 4 reviews (raters) |
|---|---|---|---|
| haiku | claude-haiku-5-5 | haiku | haiku3 to haiku7 |
| sonnet | claude-sonnet-5-5 | sonnet | sonnet3 to sonnet7 |
| opus | claude-opus-5-5 | opus | opus3 to opus7 |
| fable | claude-fable-5-2 | fable | fable3 to fable7 |

Reviews are numbered 3 to 7 so they never clash with round 3's reviews 1 and 2.

Then rows, read only: round 1 `runs/full/NN.claude.txt` (July 2026, most likely
Opus 4.8, not verified), `NN.codex.txt` and `NN.gemini.txt`; the July Claude
review is also copied as `opus48_then` exactly as in round 3. There are no
recorded human reviews (round 1 reframed H3; `runs/human/` holds only the
packet), so no human row exists to compare.

## How many reviews per tier, and why five

Chosen before any call with `round4/plan_reps.py`, which uses only the published
round 3 data. It estimates per tier, per defect catch rates from round 3 (shrunk
toward the all-tier rate) and simulates k reviews per tier. Output (2000
simulations per row, seed 20261213):

| world | k | calls | mean D | sd D | 2.5% | 97.5% |
|---|---|---|---|---|---|---|
| null (tiers exchangeable) | 2 | 32 | 0.00 | 0.275 | -0.54 | 0.54 |
| null | 3 | 48 | 0.00 | 0.160 | -0.31 | 0.31 |
| null | 4 | 64 | 0.00 | 0.115 | -0.21 | 0.24 |
| null | 5 | 80 | 0.00 | 0.089 | -0.17 | 0.20 |
| null | 6 | 96 | 0.00 | 0.075 | -0.14 | 0.16 |
| shrunk tier rates | 2 | 32 | 0.11 | 0.285 | -0.46 | 0.67 |
| shrunk tier rates | 5 | 80 | 0.10 | 0.122 | -0.13 | 0.34 |

Rule fixed before the run: the smallest k whose null standard deviation of D is
at most 0.10 defect, so that a 1.0 defect effect would sit about ten standard
deviations from zero. That is k = 5: 80 calls (4 tiers x 5 reviews x 4 batches).
k = 6 would add 16 calls for a small gain in precision.

**Ceiling effect, stated before data.** The same simulation expects D near 0.1
defect even when tiers keep their round 3 catch rates. Reviews catch about 23 to
27 of 30 defects, so no pair can gain much. The round 3 bar of 1.0 defect is
therefore close to unreachable on this corpus, and a "tiers cover each other"
verdict should not be expected. The bar is kept unchanged for continuity and is
not tuned. Q2 is the more sensitive question about tier structure.

## Materials and procedure

- Corpus, answer key and per snippet instructions unchanged from rounds 1 to 3
  (`corpus/snippets`, `corpus/truth`, `protocol/review_prompt.txt`).
- Prompts are built by `round4/build_prompts.py`, which reuses round 3's prompt
  text and wrapper unchanged (round 3 Amendment 1 form: each snippet in its own
  file, five snippets per call, line 1 of a file is line 1 of the snippet).
- Batches: each review gets its own seeded random partition of the 20 snippets
  into four batches of five (seed 20261213). All five partitions differ from each
  other and from both round 3 partitions. The same five partitions are used for
  every tier.
- Each call is one fresh helper subagent started with the Agent tool and the
  tier's model override. The helper gets the fixed text in
  `helper_prompts/<tier>__<call>.txt` (generated by the build script): read the
  prompt file, read the five snippet files it lists, write the reply verbatim to
  one answer file, use no other tool. The run folder is outside the repository.
- Note on the round's shared rule "each helper reads one prompt file": this
  round deliberately keeps round 3's one-file-per-snippet form, so a helper reads
  the prompt file plus the five snippet files it lists. Putting the snippets into
  the prompt file would bring back the line numbering fault that round 3
  Amendment 1 fixed, and would break comparability with round 3.
- Calls are launched in parallel in groups. The orchestrating session has seen
  the answer key; that is why prompts are built by script and all scoring is by
  script.
- Answers are split with `round3/ingest.py --dest round4` (unchanged; it also
  copies the then row), so nothing is re-implemented.

## Audit

Every helper transcript is checked by `round4/audit.py` and the result is
written to `round4/audit.json`: the model id on every assistant message, and
every tool call with its target. Allowed: Read on the call's prompt file and its
five snippet files, and one Write to the call's answer file. Anything else is a
violation (including any other file read, any search, shell or web tool, and
any MCP tool). A call is **excluded** if it has a violation, if any assistant
message was served by a model other than the requested id, or if
`round3/ingest.py` reports a problem with its answer (missing or malformed
section).

## Stopping and rerun rules

- Each of the 80 calls is run once. An excluded call is rerun once in a fresh
  helper; the excluded answer is kept under `round4/excluded/` with its reason.
- Hard cap: 100 helper calls in total, reruns included.
- If a call is still excluded after its rerun, the whole review it belongs to
  (that tier and review number) is left out of every analysis and reported as
  incomplete. A tier with fewer than two complete reviews is left out of the
  pair analyses and reported.
- If the session ends before all calls finish, whatever is complete is analysed
  under these rules and labelled partial.
- No call is rerun because of its content or its score.

## Scoring

Scored by `round4/analyze.py` with the existing scorer (`harness/score.py` via
`harness/metrics.py`), in round 3's three modes: headers (primary), original,
headers plus described. No model judges anything in this round. Decorrelation
note: all reviewers are one family; there is no judging step, so the
"never judge your own family" rule is met by having no judge at all. Nothing in
this round needs a cross-family judge, so no cross-family leg is pending.

## Analyses (all in the primary mode unless said otherwise)

For Q1:
- Same-tier pairs: every pair of round 4 reviews within a tier (4 x 10 = 40).
  Cross-tier pairs: every pair across tiers (6 x 25 = 150).
- For each pair: union caught, gain = union minus the better single review,
  phi of the catch vectors (left out where undefined), and disagreements (the
  number of defects one review caught and the other did not).
- D = mean cross-tier gain minus mean same-tier gain.
- **Primary interval: two-way bootstrap**, 10,000 resamples, seed 20261213:
  defects resampled with replacement, and within each tier the five reviews
  resampled with replacement; a same-tier pair whose two draws are the same
  review is left out; a resample with no same-tier pair left is skipped and
  counted.
- Also reported for continuity: the round 3 defect-only bootstrap.
- **Decision rule (round 3's, unchanged), applied to D and the two-way
  interval:**
  - "tiers cover each other" if D is at least 1.0 and the lower end is above 0;
  - "a second look is just as good" if D is below 1.0 and the upper end is
    below 2.0;
  - otherwise "inconclusive at this sample size".
  The same rule on the defect-only interval is reported. If the two disagree,
  RESULT.md calls the outcome fragile and the two-way verdict stands.

For Q2: permutation test. Statistic S = mean cross-tier disagreements minus mean
same-tier disagreements. Shuffle tier labels among the 20 reviews, keeping four
groups of five, 10,000 shuffles, seed 20261213, one-sided p = (shuffles with S
at least the observed + 1) / (10,000 + 1). Tier labels "carry information" if
p < 0.05. Note: this includes differences in how many defects a tier catches,
not only which ones; RESULT.md says which of the two drives it, from the per
tier numbers.

For Q3: D for every way of keeping exactly two round 4 reviews per tier (10^4
choices): range, median, share at or above 1.0, share below 0.

For Q4: per tier mean, min and max caught, mean false positives on the 4 clean
snippets, per type catches, and round 3's per review counts beside them. The
union of the four tiers with one review each, over all 625 choices: range and
mean of union and gain. Defects missed by every round 4 review, and by at least
half. Descriptive only; no tier ranking verdict.

Secondary, labelled exploratory because round 3 data was already seen: pooled
round 3 and round 4 (seven reviews per tier), D with the defect-only interval,
and same-tier versus cross-tier mean phi.

For Q5 (then rows, descriptive): the round 1 rows scored in the same mode;
their pairwise phi and gain, the three-family union and gain, against round 4
cross-tier mean phi and gain, and the mean phi between each round 1 review and
each round 4 tier. Caveat recorded up front: round 1 was one snippet per call
with different model versions, so differences mix model, family and format.

## Known limits

- The answer key has been public on GitHub since June 2026 and round 3's data
  since November 2026, so models may have seen either in training. This would
  push catch rates up for all tiers and shrink differences.
- One family. Nothing here speaks to other families; the then rows are context.
- 30 defects; reviews near the ceiling (see above).
- Five reviews per tier is still a small sample of run to run variation.
- Batching (five snippets per call) is kept from round 3; round 1 used one per
  call.

## Spend

Planned: 80 helper calls (20 per tier), at most 100 with reruns. Actual counts
per tier go in `round4/RESULT.md`.

## Amendment 1 (2026-12-13, after the first call, before any scoring)

The first helper call (haiku, r3-b1) showed that the helper harness requires
every subagent to end its turn through a hand-back tool (`SubagentHandback`,
logged under two names, one with an MCP prefix). The helper does not choose
this; the harness instructs it. Under the Audit rule above, which counts any
MCP tool as a violation, every call would be excluded. Round 3's audit listed
the same tool and treated it as allowed.

Change: the hand-back tool is allowed, provided its message is short (at most
200 characters; the helpers are told to reply "done") so no review content
travels outside the answer file. Every other rule is unchanged. The first
call's answer was not scored or read for content when this was written; it
was only checked to exist.

Correction to Amendment 1 (2026-12-13, same day): to check that the file
existed and had the expected section format, its first 600 characters were
displayed in the orchestrating session. Nothing was scored and no decision was
made from its content.
