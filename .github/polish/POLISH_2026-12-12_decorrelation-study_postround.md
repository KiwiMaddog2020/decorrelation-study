# Polish: decorrelation-study (round 1 re-rate)

*Generated 2026-12-12 by Claude via the Polish protocol (Endenza `plugins/endenza/skills/polish/`).*

Re-rated from evidence at `6718b38` (branch `claude/polish-dossier`), every category scored again, against the same bar as round 0 (`.github/polish/POLISH_2026-12-12_decorrelation-study.md`): showcase-ready, OVERALL ≥ 85, no craft or fit below 7, every weight-5 category at 8 or more.

```
**Polish complete: OVERALL 76.3/100 → 82.8/100 (Δ +6.5)**
  craft 74.2 → 81.0/100 · fit 78.4 → 84.6/100

Top 3 closed gaps:
1. claims.writeup-claims: 6.3 → 8.5 (authorship, Claude-Gemini wording and phi-gap sentence now match the data)
2. claims.readme-claims: 6.8 → 8.5 (best single qualified as strict, sweep-backed Claude-Gemini claim, H4 line)
3. docs.repo-map: 6.0 → 8.5 (every top-level folder mapped, audit and round 3 findable)

Top 3 still open:
1. method.power: at 6.0; n=30 defects and 4 clean controls, needs the larger pre-registered round, not polish
2. claims.results-record: at 7.3; two stale sentences in a frozen research record, an owner erratum decision
3. method.corpus: at 7.8; the planter is also a rater family, fixable only in a new round

Reports:
- .github/polish/POLISH_2026-12-12_decorrelation-study.md (audit + plan)
- .github/polish/POLISH_2026-12-12_decorrelation-study_postround.md (re-rate)
```

## What changed in round 1

All changes are text. No data file, result, run record, pre-registration or number changed, and no code changed.

- `README.md`: best single 27 qualified as strict (28 lenient) with the 3-defect margin and the post-hoc `11-d5` named; Claude-Gemini stated as the sweep supports it (lowest phi in 12/12 cells, negative in 11/12, per `docs/FORKING_PATHS.md`); H4 result added (17 caught by all, 0 missed by all, 13 split); round 3 outcome and a dated status added; repo map covers every top-level item; `make repro` / `make verify`, Python 3.10+ and pytest named; `bin/check.sh` described as it runs; headline findings moved above the map; em dashes removed.
- `docs/index.md` (published write-up): authorship now matches `corpus/MANIFEST.md:32` (Claude agents wrote and planted the corpus to the author's spec); "anti-correlated across every version" became least-correlated everywhere and anti-correlated in 11 of 12 sweep cells; "the gaps are tiny" became "mostly tiny (0.06 to 0.10 in three of the four variants)", since the stemmed 30-defect gap is 0.27; the pre-registration and follow-up links point at the files.
- `corpus/MANIFEST.md`: dated status note (reviews done, H3 reframed, `11-d5` added after reviews, which file is current).
- `docs/FORKING_PATHS.md`: em dashes out; no content change.

Checks: `bash bin/check.sh` gives 68 passed and `OK: strict results reproduce byte-identical` on both BASE and HEAD.

## 2. Per-theme tables

### Claims and findings integrity

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| CLAIMS1 | README claims match the data | 8.5 | 8.5 | 5 | 8.5 | 1.5 | Every README number matches runs/RESULTS.json and round3/RESULTS.md. Best single now reads 27 strict, 28 lenient, with the 3-defect margin and the post-hoc 11-d5 named (README.md:21-25). The Claude-Gemini claim now states the sweep result, 12/12 lowest and 11/12 negative (README.md:32-37, matching docs/FORKING_PATHS.md:99-104). H4 has its line (README.md:38-40). Short of 9: the README links runs/RESULTS_model_only.md, which still carries two stale sentences. Fit: Now serves the fail-honestly objective sentence by sentence. Weight: The README is the first place a reader takes a number from; an overclaim there undoes the study's honesty pitch. Evidence: `README.md:21`, `README.md:32`, `README.md:38`, `runs/RESULTS.json`, `docs/FORKING_PATHS.md:99` |
| CLAIMS2 | Write-up claims match the data | 8.5 | 8.5 | 5 | 8.5 | 1.5 | Authorship now matches corpus/MANIFEST.md:32 (docs/index.md:45-50, 68-71); the Claude-Gemini sentence states least-correlated everywhere and anti-correlated in 11 of 12 sweep cells (docs/index.md:161-165); the gap sentence gives 0.06 to 0.10 in three of four variants (docs/index.md:142-144). Tables unchanged. Short of 9: the owner has not yet confirmed the reworded sentences read in their voice. Fit: The write-up now practices the measurement honesty it argues for. Weight: The showcase links the Pages write-up as 'Read it'; it is the most-read surface. Evidence: `docs/index.md:45`, `docs/index.md:68`, `docs/index.md:142`, `docs/index.md:161`, `corpus/MANIFEST.md:32` |
| CLAIMS3 | Results record (RESULTS_model_only.md) | 7.0 | 7.5 | 4 | 7.3 | 3.0 | All three tables match runs/RESULTS.json. Two sentences are stale against later audits: 'flips on a single adjudication call' (runs/RESULTS_model_only.md:37) though the line-gap knob also flips H2 (docs/FORKING_PATHS.md:61-77), and 'phi gaps between the top two pairs are 0.06-0.09' (runs/RESULTS_model_only.md:45) though the lenient 30-defect gap is 0.27. Fit: CLAUDE.md marks published results as a research record that is never overwritten, so the fix is an owner call, not a silent edit. Weight: It is the canonical human-readable results file the README points to. Evidence: `runs/RESULTS_model_only.md:37`, `runs/RESULTS_model_only.md:45`, `CLAUDE.md` |
| CLAIMS4 | Every pre-registered hypothesis reported | 8.0 | 8.5 | 3 | 8.3 | 2.0 | README.md:38-40 now gives H4 with its counts (17 all caught, 0 all missed, 13 split, from harness/metrics.py). The write-up and runs/RESULTS_model_only.md still do not mention H4. Fit: Every pre-registered hypothesis now has a visible verdict at the front door. Weight: Ship-the-contradiction is the study's rule; a hypothesis that silently vanishes breaks it. Evidence: `README.md:38`, `PRE_REGISTRATION.md:40`, `harness/metrics.py:10` |
| CLAIMS5 | Answer-key provenance is consistent | 8.0 | 8.5 | 4 | 8.3 | 2.0 | corpus/MANIFEST.md:54-67 now records that the reviews are done, H3 was reframed, and 11-d5 entered after reviews, names runs/gemini_audit/RECONCILIATION.md as the earlier 29-defect record and corpus/truth/ as current, and points to docs/FORKING_PATHS.md knob B. RECONCILIATION.md itself still says 'ground truth of record' (runs/gemini_audit/RECONCILIATION.md:1). Fit: A reader of the corpus now sees the 29-to-30 step where they look. Weight: The answer key decides every score; a reader must be able to see how it reached 30. Evidence: `corpus/MANIFEST.md:54`, `runs/gemini_audit/RECONCILIATION.md:68`, `docs/FORKING_PATHS.md:39` |
| CLAIMS6 | Honesty discipline | 9.0 | 9.5 | 5 | 9.3 | 1.0 | Pre-registration frozen before data (PRE_REGISTRATION.md), the missed 1.20x bar ships (README.md:20-25), H2 shipped as unresolved (README.md:26-31), H3 withdrawn rather than faked (README.md:104-111), and an adversarial audit is in the repo (ROBUSTNESS_AUDIT_R2.md:14-33). Held back from 10 by the post-hoc 11-d5 adjudication (docs/FORKING_PATHS.md:39-58). Fit: Directly delivers the objective. Weight: Honest measurement is the study's stated point; it is what a hiring reviewer is meant to see. Evidence: `PRE_REGISTRATION.md`, `ROBUSTNESS_AUDIT_R2.md:14`, `README.md:26` |

### Research design and statistics

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| METHOD1 | Pre-registration quality | 8.5 | 9.0 | 4 | 8.8 | 1.5 | Hypotheses, metrics, decision rule and five declared limitations (PRE_REGISTRATION.md:60-100); amendment logged before data. Matcher constants were not named (docs/FORKING_PATHS.md:80-93). Fit: Fits the pilot goal; the gaps are documented and frozen for round 2 (round2/PRE_REGISTRATION_R2.md). Weight: It is the honesty anchor the README names. Evidence: `PRE_REGISTRATION.md:60`, `PRE_REGISTRATION_AMENDMENT.md`, `round2/PRE_REGISTRATION_R2.md` |
| METHOD2 | Forking-paths disclosure | 8.0 | 8.5 | 4 | 8.3 | 2.0 | docs/FORKING_PATHS.md names five knobs with verified numbers and a 12-cell sweep (docs/FORKING_PATHS.md:95-111). The sweep code is not in the repo ('no new analysis code shipped', docs/FORKING_PATHS.md:18), so the 11/12 and 12/12 results cannot be rerun from a checkout. Fit: Fits; a stranger can follow the reasoning but not rerun the sweep. Weight: It is what turns the H2 flip from a weakness into a finding. Evidence: `docs/FORKING_PATHS.md:18`, `docs/FORKING_PATHS.md:95` |
| METHOD3 | Sample size and uncertainty | 5.5 | 6.5 | 4 | 6.0 | 4.5 | Round 1 reports phi point estimates with no intervals (runs/RESULTS_model_only.md:39-43); false-positive rates rest on 4 controls (ROBUSTNESS_AUDIT_R2.md:156-158). Round 3 does add a bootstrap interval (round3/RESULTS.md:32). Fit: The study says so openly, which serves the honesty goal, but the core numbers stay inside the noise. Weight: Every round-1 comparison rides on n=30 defects and 4 clean controls. Evidence: `runs/RESULTS_model_only.md:39`, `round3/RESULTS.md:32`, `ROBUSTNESS_AUDIT_R2.md:156` |
| METHOD4 | Corpus design | 7.5 | 8.0 | 4 | 7.8 | 2.5 | 30 defects over 7 types (corpus/MANIFEST.md:9-14), self-checked by separate agents and blind-audited by Gemini (corpus/MANIFEST.md:32-44). The planter is also a rater family (PRE_REGISTRATION.md:79-85), and defects cluster (snippet 11 carries 5). Fit: Fits a pilot; the declared limits keep it honest. Weight: The planted defects are the instrument. Evidence: `corpus/MANIFEST.md:9`, `corpus/MANIFEST.md:32`, `corpus/truth/11.json` |
| METHOD5 | Round 3 extension | 8.0 | 8.0 | 3 | 8.0 | 2.0 | Pre-registered before any call (round3/PRE_REGISTRATION_R3.md:3-4), generated results with a bootstrap and a limits section (round3/RESULTS.md), tested (tests/test_round3.py). Now summarized in the README with its outcome and interval (README.md:113-119). Not in the write-up. Fit: Visible from the front door; the write-up still predates it. Weight: It is the newest result and extends the question to tiers of one family. Evidence: `round3/PRE_REGISTRATION_R3.md:3`, `round3/RESULTS.md:32`, `README.md:113` |

### Reproducibility and engineering

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| REPRO1 | Offline reproduction gate | 9.0 | 9.5 | 5 | 9.3 | 1.0 | make verify regenerates runs/RESULTS.json and diffs against git (Makefile:39-45); it printed 'OK: strict results reproduce byte-identical' on BASE. Stdlib only. Lenient and align outputs are not pinned (ROBUSTNESS_AUDIT_R2.md:268-269). Fit: Directly delivers 'the numbers above reproduce from it'. Weight: The write-up's last paragraph stakes the study on reproduction. Evidence: `Makefile:39`, `harness/metrics.py:151` |
| REPRO2 | Test suite | 8.0 | 8.5 | 4 | 8.3 | 2.0 | 68 pytest tests pass in under 1 s (bash bin/check.sh on BASE), including a pin against the committed results (tests/test_score.py:171). No tests for harness/align_report.py or harness/reconcile_audit.py. Fit: Covers the code paths that produce published numbers. Weight: Tests are what keep the scorer from drifting silently. Evidence: `tests/test_score.py:171`, `tests/test_round3.py`, `bin/check.sh` |
| REPRO3 | Harness code quality | 7.0 | 8.0 | 3 | 7.5 | 3.0 | Clear module docstrings (harness/score.py:1-40), pure compute() (harness/metrics.py:57-59). Matcher constants are inline literals (harness/score.py:128 '<= 1', harness/score.py:137 'best_score = 2'), several imports per line (harness/score.py:13). ruff with its default rules reports 43 findings, mostly import order and style; pyflakes rules (F) report 0. Fit: Readable enough to audit, which is the use here. Weight: A reviewer reading the scorer judges the whole study by it. Evidence: `harness/score.py:13`, `harness/score.py:128`, `harness/metrics.py:57` |
| REPRO4 | Variant runs cannot clobber the pin | 9.0 | 9.0 | 3 | 9.0 | 1.0 | Non-default modes write runs/RESULTS_<mode>.json (harness/metrics.py:45-54), covered by tests/test_score.py:177, and ignored in .gitignore:6. Fit: Closes the W6 trap from ROBUSTNESS_AUDIT_R2.md. Weight: The earlier audit found the reproduce path overwrote the pin. Evidence: `harness/metrics.py:45`, `tests/test_score.py:177`, `.gitignore` |
| REPRO5 | Dependencies and environment | 9.0 | 9.5 | 2 | 9.3 | 1.0 | README.md:74 states Python 3.10+, standard library only, no network; README.md:94 says the checks need pytest. No requirements file declares pytest. Fit: Fits a small offline study. Weight: Fewer moving parts make reproduction easy. Evidence: `README.md:74`, `README.md:94`, `Makefile:3` |
| REPRO6 | Live review runners | 7.0 | 7.5 | 2 | 7.3 | 3.0 | harness/run_gemini_reviews.py and harness/run_codex_reviews.py shell out to vendor CLIs; README.md:87-89 says scoring is offline. Not rerunnable without accounts. Fit: Documented honestly; re-running needs paid access. Weight: They produced the data but are not needed to reproduce the scores. Evidence: `harness/run_gemini_reviews.py`, `harness/run_codex_reviews.py`, `README.md:87` |

### Documentation and navigation

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| DOCS1 | README first screen | 8.5 | 8.5 | 5 | 8.5 | 1.5 | Question, why, write-up link and headline findings now sit in README.md:1-40, above the map; zero em dashes; Status adds round 3 and a dated line (README.md:104-121). Short of 9: the opening paragraph is dense and there is no one-line 'how to check it yourself' above the fold. Fit: A cold reader gets what, why and the results in the first screen. Weight: The portfolio links to the repo; the README is the first thing read. Evidence: `README.md:1`, `README.md:19`, `README.md:120` |
| DOCS2 | Repository map | 8.5 | 8.5 | 4 | 8.5 | 1.5 | 'What's here' (README.md:42-70) now names every top-level item, including round2/, round3/, probes/, protocol/, tests/, the audit and the forking-paths ledger, and flags snippet 001 as the smoke pilot. Fit: A reviewer can find the audit and round 3 from the README. Weight: Twelve top-level folders and files need a map. Evidence: `README.md:42`, `README.md:64` |
| DOCS3 | Reproduce and check instructions | 8.5 | 8.5 | 4 | 8.5 | 1.5 | README.md:72-89 names make repro and make verify, the three commands, and which file each run writes; README.md:94 says bin/check.sh runs pytest then make verify, matching bin/check.sh:6-7. Commands rerun clean after the change. Fit: The one-command gate is now visible. Weight: These are the commands a skeptic runs first. Evidence: `README.md:72`, `README.md:94`, `bin/check.sh:6`, `Makefile:39` |
| DOCS4 | Contributor and agent guide | 8.5 | 8.5 | 2 | 8.5 | 1.5 | CLAUDE.md states build commands, layout, house rules and invariants (frozen pre-registrations, never lint corpus snippets). Fit: Fits a solo research repo. Weight: It keeps future edits from breaking frozen records. Evidence: `CLAUDE.md` |
| DOCS5 | House style compliance | 8.5 | 8.5 | 2 | 8.5 | 1.5 | 0 em dashes in README.md, docs/index.md and docs/FORKING_PATHS.md after the cleanup (grep). Remaining ones are a test that asserts their absence (tests/test_round3.py:237) and a run record (runs/human/PACKET.md), which stay as recorded. Fit: User-facing text now follows CLAUDE.md. Weight: CLAUDE.md sets a no-em-dash rule for user-facing text. Evidence: `README.md`, `docs/FORKING_PATHS.md:31`, `tests/test_round3.py:237` |

### Published write-up and site

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| SITE1 | Write-up argument and prose | 8.5 | 9.0 | 5 | 8.8 | 1.5 | Plain-language box for non-specialists (docs/index.md:12-17), one claim per section, a table for each result (docs/index.md:93-97, 135-139), and an honest close. Long (246 lines) for a 9-minute read, and round 3 is absent. Fit: Carries the study's thesis well. Weight: It is the artifact the showcase links as 'Read it'. Evidence: `docs/index.md:12`, `docs/index.md:93`, `docs/index.md:218` |
| SITE2 | Write-up links and references | 8.0 | 8.0 | 3 | 8.0 | 2.0 | The pre-registration link now points at the file (docs/index.md:61) and the follow-up design is linked (docs/index.md:213-214). The byline link to '/' (docs/index.md:246) was not checked live. Fit: Two of three references now reach their source in one click. Weight: A reader who doubts a sentence should reach its source in one click. Evidence: `docs/index.md:61`, `docs/index.md:214`, `docs/index.md:246` |
| SITE3 | Site build and metadata | 8.0 | 8.5 | 3 | 8.3 | 2.0 | Jekyll config with baseurl and sitemap (docs/_config.yml), layout with canonical, Open Graph and Twitter tags (docs/_layouts/default.html:1-30). Live render not checked in this pass. Fit: Fits a single-article research site. Weight: Social cards and titles decide how the link looks when shared. Evidence: `docs/_config.yml`, `docs/_layouts/default.html` |
| SITE4 | What the site publishes | 8.0 | 8.0 | 2 | 8.0 | 2.0 | docs/ holds the write-up plus four research notes, all public by design (CLAUDE.md layout). The write-up carries an author contact card on purpose (docs/index.md:19-22). Fit: Matches the stated intent. Weight: Everything under docs/ goes live. Evidence: `docs/index.md:19`, `CLAUDE.md` |

### Showcase readiness

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| SHOWCASE1 | Two-minute cold read | 8.0 | 8.5 | 5 | 8.3 | 2.0 | README.md:1-40 gives the question, results with their qualifiers and the honesty move; the write-up's three overstatements are fixed (docs/index.md:45, 142, 161). A close reader who follows the README link to runs/RESULTS_model_only.md still meets two stale sentences (runs/RESULTS_model_only.md:37, 45). Fit: Serves the portfolio goal; one linked record still lags. Weight: This is the bar the portfolio sets. Evidence: `README.md:1`, `docs/index.md:161`, `runs/RESULTS_model_only.md:37` |
| SHOWCASE2 | Repository hygiene | 8.5 | 8.5 | 2 | 8.5 | 1.5 | .gitignore covers caches and variant results (.gitignore:1-8); no stray temp files in the tree; the smoke snippet 001 is documented (corpus/MANIFEST.md:3-4). Fit: Fits. Weight: Stray files make a research repo look careless. Evidence: `.gitignore`, `corpus/MANIFEST.md:3` |
| SHOWCASE3 | License clarity | 8.0 | 8.0 | 2 | 8.0 | 2.0 | MIT LICENSE present; README.md:123-125 says code is MIT and prose is the author's. The corpus and review data have no stated terms. Fit: Clear for code, silent for data. Weight: Reuse terms matter for a public dataset. Evidence: `LICENSE`, `README.md:125` |
| SHOWCASE4 | Automated checks | 7.0 | 8.5 | 2 | 7.8 | 3.0 | No CI by explicit house rule (CLAUDE.md 'No GitHub Actions'); bin/check.sh is the local gate and passes. Fit: Fits the owner's rule; a visitor sees no badge. Weight: Checks keep the pin honest between edits. Evidence: `CLAUDE.md`, `bin/check.sh` |

## 3. Composite score (importance-weighted /100)

```
theme                              CRAFT/10  FIT/10    WEIGHT(Σraw)   contrib
─────────────────────────────────────────────────────────────────────────────
Claims and findings integrity (6 cats)     8.23    8.54      26 (24.8%)     20.84
Research design and statistics (5 cats)     7.47    8.00      19 (18.1%)     14.06
Reproducibility and engineering (6 cats)     8.26    8.76      19 (18.1%)     15.47
Documentation and navigation (5 cats)     8.50    8.50      17 (16.2%)     13.76
Published write-up and site (4 cats)     8.19    8.50      13 (12.4%)     10.37
Showcase readiness (4 cats)            7.91    8.41      11 (10.5%)      8.58
─────────────────────────────────────────────────────────────────────────────
Σraw weight = 105
Overall Craft /100 = 10 × Σ(wᵢ·craftᵢ) = 81.0
Overall Fit   /100 = 10 × Σ(wᵢ·fitᵢ)   = 84.6
OVERALL       /100 = (Craft + Fit) / 2 = 82.8
```

**OVERALL 82.8 / 100** (craft 81.0, fit 84.6).

Bars: OVERALL ≥ 85: not met. No craft or fit below 7: not met (method.power). Every weight-5 category at 8 or more: met.

## 4. Top 10 highest-leverage gaps

| # | Gap | Category | Gap × weight | Estimated cost | Round target |
|---|---|---|---|---|---|
| 1 | Needs new data; deferred to a future round (intervals, bigger-n). | method.power Sample size and uncertainty | 18.0 | L | deferred |
| 2 | Owner decides whether to add a dated erratum note (erratum). | claims.results-record Results record (RESULTS_model_only.md) | 12.0 | S | deferred |
| 3 | Deferred to a scaled round (independent-planter). | method.corpus Corpus design | 10.0 | L | deferred |
| 4 | Owner erratum on the results record closes the last gap. | showcase.cold-read Two-minute cold read | 10.0 | S | owner |
| 5 | Name the matcher constants without changing values (named-constants); needs owner sign-off since it touches the scorer. | repro.code-quality Harness code quality | 9.0 | S | R2 |
| 6 | Hold; RECONCILIATION.md is a dated record. | claims.provenance Answer-key provenance is consistent | 8.0 | S | deferred |
| 7 | Commit a small sweep script that drives harness/score.py and prints the 12 cells (sweep-script). | method.forking-paths Forking-paths disclosure | 8.0 | M | R2 |
| 8 | Add a test for align_report (align-tested). | repro.tests Test suite | 8.0 | S | R2 |
| 9 | Hold; the last step is the owner's erratum on the results record. | claims.readme-claims README claims match the data | 7.5 | S | owner |
| 10 | Owner confirms the reworded sentences. | claims.writeup-claims Write-up claims match the data | 7.5 | S | owner |

## Deltas against round 0

OVERALL 76.3 → 82.8 (Δ +6.5); craft 74.2 → 81.0; fit 78.4 → 84.6.

| Category | Before | After | Δ |
|---|---|---|---|
| claims.readme-claims README claims match the data | 6.8 | 8.5 | +1.7 |
| claims.writeup-claims Write-up claims match the data | 6.3 | 8.5 | +2.2 |
| claims.hypothesis-coverage Every pre-registered hypothesis reported | 5.8 | 8.3 | +2.5 |
| claims.provenance Answer-key provenance is consistent | 6.3 | 8.3 | +2.0 |
| method.round3 Round 3 extension | 7.5 | 8.0 | +0.5 |
| repro.deps Dependencies and environment | 8.8 | 9.3 | +0.5 |
| docs.readme-first README first screen | 7.5 | 8.5 | +1.0 |
| docs.repo-map Repository map | 6.0 | 8.5 | +2.5 |
| docs.repro-docs Reproduce and check instructions | 7.3 | 8.5 | +1.2 |
| docs.house-style House style compliance | 6.5 | 8.5 | +2.0 |
| site.writeup-links Write-up links and references | 6.8 | 8.0 | +1.2 |
| showcase.cold-read Two-minute cold read | 7.8 | 8.3 | +0.5 |

## Stall guard

One round done. Round 1 closed 6.5 of the 8.7 points between 76.3 and the 85 target (75% of the remaining gap), so it was a strong round, not a weak one. A Round 2 would do the code-touching items that need owner sign-off: commit the 12-cell sweep script behind `docs/FORKING_PATHS.md`, pin the lenient and align outputs in `make verify`, add a test for `harness/align_report.py`, name the matcher constants in `harness/score.py` without changing values, and check the live Pages render. With the owner's erratum on `runs/RESULTS_model_only.md`, that should reach about 85 to 86.

One bar cannot be met by polishing: the floor (no craft or fit below 7) fails on method.power, which needs a larger corpus and new data, as `round2/PRE_REGISTRATION_R2.md` already plans. That is a research decision, not a cleanup item.

## Open questions for human judgment

1. `runs/RESULTS_model_only.md:37` says H2 "flips on a single adjudication call" and `:45` says "the phi gaps between the top two pairs are 0.06-0.09". The audits show the line-gap knob also flips H2, and the stemmed 30-defect gap is 0.27. Add a dated erratum note, or keep the record frozen and rely on `docs/FORKING_PATHS.md`?
2. Please read the reworded write-up sentences (authorship, Claude-Gemini, phi gaps) and confirm they read in your voice before merging; the page is live on GitHub Pages.
3. Add a round 3 postscript to the write-up, and an H4 sentence?
4. State terms for the corpus and review data?
5. Approve the Round 2 code items above (they touch the scorer and the verify gate, so they need your sign-off under the house rules).
