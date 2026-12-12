# Decorrelation study: do AI code reviewers have complementary blind spots?

A small, pre-registered experiment. Three AI models (Claude, Codex, Gemini) and
one human review the same 20 code snippets with planted defects, blind, and we ask
whether their blind spots line up or cover for each other.

It is the measured follow-up to a practitioner observation: in a real multi-model
review system, half the defects in one batch were caught by a single model family,
and the *weakest* model made the most unique catches. That was n=12, one run. This
study is the attempt to measure it honestly. The question matters beyond code
review: any system that improves itself has to grade its own work, and a grader is
blind to the mistakes it would make itself. The escape is a checker whose errors
are not correlated with the thing being checked.

**Read the write-up:** [Do AI code reviewers have complementary blind spots?](https://kiwimaddog2020.github.io/decorrelation-study/)

**The research program it sits inside:** [`docs/RESEARCH_AGENDA.md`](docs/RESEARCH_AGENDA.md). Decorrelation depreciates within a medium; the durable engine is acquiring new senses, and the human is the first new medium.

## Headline findings (model-only; H3 was the wrong test, see below)

- **Combining models helps, but modestly.** The three together caught all 30
  defects; the best single model (Gemini) caught 27 with the pre-registered strict
  matcher (28 with the lenient one). A real but small gain (about 1.1x), below the
  1.2x threshold I pre-registered as interesting. The margin is 3 defects, and one of
  them (11-d5) entered the answer key after the reviews were visible.
- **The correlation prediction could not be resolved.** Whether the most-similar
  pair of models is Claude-Codex or Gemini-Codex flips on the scoring instrument:
  at least two entangled choices (the matcher line-gap tolerance and the post-hoc
  11-d5 answer-key addition, the latter adjudicated after the reviews were visible),
  with gaps that are noise at n=30. So it is reported as unresolved, not confirmed.
  The scoring instrument has a blind spot too, and it pointed at the answer I wanted.
- **What held up across every analysis:** Claude and Gemini are the most
  decorrelated pair (lowest phi in all 12 cells of the scoring sweep in
  [`docs/FORKING_PATHS.md`](docs/FORKING_PATHS.md); their phi is slightly negative in
  all four reported variants and in 11 of the 12 cells), and **Codex caught 0/4
  performance defects** while Gemini caught all four. Models are blind to different
  *kinds* of bug. That is the durable result.
- **H4 (exploratory) found no shared blind spot.** No defect was missed by all three
  models; 17 were caught by all three and 13 split. So unanimity never marked a
  defect everyone missed here.

## What's here

- [`PRE_REGISTRATION.md`](PRE_REGISTRATION.md): hypotheses, metrics, scoring rules,
  and limitations, frozen in git before any review was collected. The honesty anchor.
- [`PRE_REGISTRATION_AMENDMENT.md`](PRE_REGISTRATION_AMENDMENT.md): procedure fixes
  logged transparently, before data, after a smoke test.
- `corpus/`: 20 realistic Python snippets (`snippets/`) with their exact ground
  truth (`truth/`). 16 defective + 4 clean controls, 30 planted defects across seven
  types. Claude agents generated and planted them, other agents checked them, and
  Gemini audited them blind. [`corpus/MANIFEST.md`](corpus/MANIFEST.md) describes the
  set. Snippet `001` is the smoke pilot, not part of the study.
- `runs/gemini_audit/`: the blind external audit that found defects in my own
  "clean" controls, and the [reconciliation](runs/gemini_audit/RECONCILIATION.md).
- `runs/full/`: every reviewer's blind review, one file per (snippet, rater).
- `harness/`: the scoring code (`score.py`), metrics (`metrics.py`), and the
  generation, audit, and review runners.
- [`runs/RESULTS_model_only.md`](runs/RESULTS_model_only.md): the round 1 results.
- [`ROBUSTNESS_AUDIT_R2.md`](ROBUSTNESS_AUDIT_R2.md) and
  [`docs/FORKING_PATHS.md`](docs/FORKING_PATHS.md): an adversarial audit of the study
  and a ledger of every scoring choice that can move a result, with the numbers.
- [`round2/PRE_REGISTRATION_R2.md`](round2/PRE_REGISTRATION_R2.md): a frozen plan for
  a larger round that fixes those choices in advance. Not yet run.
- [`round3/`](round3/README.md): round 3, four Claude tiers with two reviews each,
  with its own pre-registration and [results](round3/RESULTS.md).
- [`probes/`](probes/PROTOCOL.md): the follow-up divergence probe protocol and a
  first probe.
- `protocol/review_prompt.txt`: the exact reviewer instructions.
- `tests/`, `Makefile`, `bin/check.sh`: the test suite and the offline checks.
- `docs/`: the published write-up and research notes (GitHub Pages source).

## Reproduce

Needs Python 3.10 or newer and nothing else (standard library only, no network).

```bash
make repro    # the three commands below, in order
make verify   # regenerate the strict results and fail if they differ from git

python3 harness/align_report.py          # every cited defect line is live code
python3 harness/metrics.py               # strict (pre-registered) scoring
SCORE_STEM=1 python3 harness/metrics.py  # the lenient sensitivity variant
```

The strict run writes `runs/RESULTS.json`; the lenient run writes
`runs/RESULTS_lenient.json`, so it never overwrites the committed numbers.
The audit and review runners call the Gemini and Codex CLIs; the corpus, ground
truth, and recorded reviews are all in the repo, so the scoring and metrics
reproduce offline.

## Checks

```bash
bash bin/check.sh   # pytest suite (needs pytest), then make verify; PYTHON=/path/to/python picks the interpreter
```

## The discipline

Planted defects were audited by Gemini for fairness and completeness before any
review ran. Model reviewers ran clean-room (no planting context, no answer key).
A clean null result is as publishable as a clean positive; the study is built so it
can fail honestly, and where it could not support a prediction, it says so.

## Status

H3, the human-decorrelation centerpiece, was posed as code review, which turned out
to measure code-reading skill rather than decorrelation for a non-coding operator.
Rather than fake it, the study reframes H3 as a measurement lesson and a better
experiment, where a human and the models evaluate real product flows, designed in
[`docs/FOLLOWUP_human_product_decorrelation.md`](docs/FOLLOWUP_human_product_decorrelation.md).
The model-only results (H1/H2/H4/H5) stand as the pilot.

Round 3 (November 2026) asked a narrower question: is a second review from a
different Claude tier better than a second review from the same model? Under its
pre-registered rule the answer was no: a second look from the same tier was just as
good (mean gain difference 0.04 defects, bootstrap 95% interval -0.58 to 0.67).
See [`round3/RESULTS.md`](round3/RESULTS.md), which also lists what that sample
cannot support.

Status as of 2026-12-12: rounds 1 and 3 are complete; the larger round 2 is
pre-registered and not yet run.

## License

Code is MIT licensed (see LICENSE); the prose is the author's.
