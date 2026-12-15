# Polish: decorrelation-study (round 0)

*Generated 2026-12-12 by Claude via the Polish protocol (Endenza `plugins/endenza/skills/polish/`).*

## 1. Subject + bar

- **Subject:** the whole decorrelation-study repository: claims, data records, harness, docs and the published write-up.
- **Project:** decorrelation-study
- **Project objectives:** (1) A small pre-registered test of whether AI code reviewers from different model families have complementary blind spots. (2) Built so it can fail honestly: every claim backed by the committed data, nulls shipped as findings. (3) Every published number reproduces offline from a fresh checkout.
- **Bar:** showcase-ready. A hiring reviewer at an AI lab opens this repo cold from the portfolio site. Bars: OVERALL ≥ 85, no craft or fit below 7, every weight-5 category at 8 or more. Calibrated against the README's own promise that the study "can fail honestly, and where it could not support a prediction, it says so".
- **Methodology:** three-number rating per category (craft 0-10 × fit 0-10 × importance weight 1-5), importance-weighted composite OVERALL /100, top-N leverage gaps, sequenced 10/10 plan.
- **Base commit:** `5999ec8` on `main`.
- **Data rule for this pass:** no data, results, run records or published numbers change. Where wording outruns the data, the wording changes and the PR says so.

How the claims were checked: every number in README.md and docs/index.md was compared with `runs/RESULTS.json`, `runs/RESULTS_model_only.md`, `round3/RESULTS.md` and a fresh run of `harness/metrics.py` (strict and `SCORE_STEM=1`). The 29-defect variants were recomputed in memory by dropping `11-d5` from the id list, without touching any tracked file. Results: strict 30 gives Claude-Gemini phi -0.184, Claude-Codex +0.327, Gemini-Codex +0.267; strict 29 gives -0.154, +0.318, +0.406; stemmed 30 gives -0.147, +0.441, +0.169; stemmed 29 gives -0.107, +0.435, +0.335. All headline counts (27, 23, 21 of 30; union 30; payoff 1.11x) match.

## 2. Per-theme tables

### Claims and findings integrity

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| CLAIMS1 | README claims match the data | 6.5 | 7.0 | 5 | 6.8 | 3.5 | Numbers are right: 30/30 union, 27 best single, 1.1x (README.md:37-39 match runs/RESULTS.json). But 'their errors are anti-correlated' (README.md:47) is stated flat while docs/FORKING_PATHS.md:101-104 shows it holds in the 4 reported variants and 11 of 12 sweep cells; best single 27 carries no strict-matcher qualifier though the lenient variant gives 28 (docs/FORKING_PATHS.md:37); the pre-registered H4 is never mentioned. Fit: Serves the 'build it so it can fail honestly' objective in spirit, but three phrasings say a little more than the data does. Weight: The README is the first place a reader takes a number from; an overclaim there undoes the study's honesty pitch. Evidence: `README.md:37`, `README.md:47`, `runs/RESULTS.json`, `docs/FORKING_PATHS.md:99` |
| CLAIMS2 | Write-up claims match the data | 6.0 | 6.5 | 5 | 6.3 | 4.0 | Tables match data (docs/index.md:91-95, 132-136). Three overstatements: 'I wrote 20 small, realistic Python functions' (docs/index.md:45) and 'I am the person who planted the defects' (docs/index.md:67) while corpus/MANIFEST.md:32 says 20 Claude agents generated them, which is pre-registered limitation 2 (PRE_REGISTRATION.md:79); 'Across every version of the analysis their mistakes are anti-correlated' (docs/index.md:158-159) is true for 4 reported variants, 11 of 12 sweep cells; 'the gaps between the top pairs are tiny' (docs/index.md:140-141) while the stemmed 30-defect gap is 0.27 (+0.441 vs +0.169). Fit: The write-up's whole argument is honest measurement, so an authorship or robustness overstatement cuts against its own thesis. Weight: The showcase links the Pages write-up as 'Read it'; it is the most-read surface. Evidence: `docs/index.md:45`, `docs/index.md:67`, `docs/index.md:158`, `corpus/MANIFEST.md:32`, `PRE_REGISTRATION.md:79` |
| CLAIMS3 | Results record (RESULTS_model_only.md) | 7.0 | 7.5 | 4 | 7.3 | 3.0 | All three tables match runs/RESULTS.json. Two sentences are stale against later audits: 'flips on a single adjudication call' (runs/RESULTS_model_only.md:37) though the line-gap knob also flips H2 (docs/FORKING_PATHS.md:61-77), and 'phi gaps between the top two pairs are 0.06-0.09' (runs/RESULTS_model_only.md:45) though the lenient 30-defect gap is 0.27. Fit: CLAUDE.md marks published results as a research record that is never overwritten, so the fix is an owner call, not a silent edit. Weight: It is the canonical human-readable results file the README points to. Evidence: `runs/RESULTS_model_only.md:37`, `runs/RESULTS_model_only.md:45`, `CLAUDE.md` |
| CLAIMS4 | Every pre-registered hypothesis reported | 5.5 | 6.0 | 3 | 5.8 | 4.5 | H1, H2, H3 and H5 are reported (README.md:35-49, 76-83). H4 (PRE_REGISTRATION.md:40-43) is computed by harness/metrics.py (all models missed 0, split 13) but absent from the README, the write-up and runs/RESULTS_model_only.md, as ROBUSTNESS_AUDIT_R2.md W7 noted. Fit: A reader cannot see that H4 was tested and came out null. Weight: Ship-the-contradiction is the study's rule; a hypothesis that silently vanishes breaks it. Evidence: `PRE_REGISTRATION.md:40`, `harness/metrics.py:10`, `ROBUSTNESS_AUDIT_R2.md:143` |
| CLAIMS5 | Answer-key provenance is consistent | 6.0 | 6.5 | 4 | 6.3 | 4.0 | corpus/MANIFEST.md:10 says 30 defects; runs/gemini_audit/RECONCILIATION.md:68 says 29 and is called 'ground truth of record'. The 30th (11-d5) was added after reviews were visible (docs/FORKING_PATHS.md:39-46), but the manifest does not say so, and its 'Open verification steps (not yet done)' (corpus/MANIFEST.md:47) lists the 60 reviews that are done. Fit: The disclosure exists, but only in the audit files, not where a reader of the corpus looks. Weight: The answer key decides every score; a reader must be able to see how it reached 30. Evidence: `corpus/MANIFEST.md:10`, `corpus/MANIFEST.md:47`, `runs/gemini_audit/RECONCILIATION.md:68`, `docs/FORKING_PATHS.md:39` |
| CLAIMS6 | Honesty discipline | 9.0 | 9.5 | 5 | 9.3 | 1.0 | Pre-registration frozen before data (PRE_REGISTRATION.md), the missed 1.20x bar ships (README.md:37-39), H2 shipped as unresolved (README.md:40-45), H3 withdrawn rather than faked (README.md:76-83), and an adversarial audit is in the repo (ROBUSTNESS_AUDIT_R2.md:14-33). Held back from 10 by the post-hoc 11-d5 adjudication (docs/FORKING_PATHS.md:39-58). Fit: Directly delivers the objective. Weight: Honest measurement is the study's stated point; it is what a hiring reviewer is meant to see. Evidence: `PRE_REGISTRATION.md`, `ROBUSTNESS_AUDIT_R2.md:14`, `README.md:40` |

### Research design and statistics

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| METHOD1 | Pre-registration quality | 8.5 | 9.0 | 4 | 8.8 | 1.5 | Hypotheses, metrics, decision rule and five declared limitations (PRE_REGISTRATION.md:60-100); amendment logged before data. Matcher constants were not named (docs/FORKING_PATHS.md:80-93). Fit: Fits the pilot goal; the gaps are documented and frozen for round 2 (round2/PRE_REGISTRATION_R2.md). Weight: It is the honesty anchor the README names. Evidence: `PRE_REGISTRATION.md:60`, `PRE_REGISTRATION_AMENDMENT.md`, `round2/PRE_REGISTRATION_R2.md` |
| METHOD2 | Forking-paths disclosure | 8.0 | 8.5 | 4 | 8.3 | 2.0 | docs/FORKING_PATHS.md names five knobs with verified numbers and a 12-cell sweep (docs/FORKING_PATHS.md:95-111). The sweep code is not in the repo ('no new analysis code shipped', docs/FORKING_PATHS.md:18), so the 11/12 and 12/12 results cannot be rerun from a checkout. Fit: Fits; a stranger can follow the reasoning but not rerun the sweep. Weight: It is what turns the H2 flip from a weakness into a finding. Evidence: `docs/FORKING_PATHS.md:18`, `docs/FORKING_PATHS.md:95` |
| METHOD3 | Sample size and uncertainty | 5.5 | 6.5 | 4 | 6.0 | 4.5 | Round 1 reports phi point estimates with no intervals (runs/RESULTS_model_only.md:39-43); false-positive rates rest on 4 controls (ROBUSTNESS_AUDIT_R2.md:156-158). Round 3 does add a bootstrap interval (round3/RESULTS.md:32). Fit: The study says so openly, which serves the honesty goal, but the core numbers stay inside the noise. Weight: Every round-1 comparison rides on n=30 defects and 4 clean controls. Evidence: `runs/RESULTS_model_only.md:39`, `round3/RESULTS.md:32`, `ROBUSTNESS_AUDIT_R2.md:156` |
| METHOD4 | Corpus design | 7.5 | 8.0 | 4 | 7.8 | 2.5 | 30 defects over 7 types (corpus/MANIFEST.md:9-14), self-checked by separate agents and blind-audited by Gemini (corpus/MANIFEST.md:32-44). The planter is also a rater family (PRE_REGISTRATION.md:79-85), and defects cluster (snippet 11 carries 5). Fit: Fits a pilot; the declared limits keep it honest. Weight: The planted defects are the instrument. Evidence: `corpus/MANIFEST.md:9`, `corpus/MANIFEST.md:32`, `corpus/truth/11.json` |
| METHOD5 | Round 3 extension | 8.0 | 7.0 | 3 | 7.5 | 3.0 | Pre-registered before any call (round3/PRE_REGISTRATION_R3.md:3-4), generated results with a bootstrap and a limits section (round3/RESULTS.md:1-4, 136-144), tested (tests/test_round3.py). Not linked from the README or write-up. Fit: Invisible from the front door, so it does not yet serve the showcase goal. Weight: It is the newest result and extends the question to tiers of one family. Evidence: `round3/PRE_REGISTRATION_R3.md:3`, `round3/RESULTS.md`, `tests/test_round3.py` |

### Reproducibility and engineering

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| REPRO1 | Offline reproduction gate | 9.0 | 9.5 | 5 | 9.3 | 1.0 | make verify regenerates runs/RESULTS.json and diffs against git (Makefile:39-45); it printed 'OK: strict results reproduce byte-identical' on BASE. Stdlib only. Lenient and align outputs are not pinned (ROBUSTNESS_AUDIT_R2.md:268-269). Fit: Directly delivers 'the numbers above reproduce from it'. Weight: The write-up's last paragraph stakes the study on reproduction. Evidence: `Makefile:39`, `harness/metrics.py:151` |
| REPRO2 | Test suite | 8.0 | 8.5 | 4 | 8.3 | 2.0 | 68 pytest tests pass in under 1 s (bash bin/check.sh on BASE), including a pin against the committed results (tests/test_score.py:171). No tests for harness/align_report.py or harness/reconcile_audit.py. Fit: Covers the code paths that produce published numbers. Weight: Tests are what keep the scorer from drifting silently. Evidence: `tests/test_score.py:171`, `tests/test_round3.py`, `bin/check.sh` |
| REPRO3 | Harness code quality | 7.0 | 8.0 | 3 | 7.5 | 3.0 | Clear module docstrings (harness/score.py:1-40), pure compute() (harness/metrics.py:57-59). Matcher constants are inline literals (harness/score.py:128 '<= 1', harness/score.py:137 'best_score = 2'), several imports per line (harness/score.py:13). ruff with its default rules reports 43 findings, mostly import order and style; pyflakes rules (F) report 0. Fit: Readable enough to audit, which is the use here. Weight: A reviewer reading the scorer judges the whole study by it. Evidence: `harness/score.py:13`, `harness/score.py:128`, `harness/metrics.py:57` |
| REPRO4 | Variant runs cannot clobber the pin | 9.0 | 9.0 | 3 | 9.0 | 1.0 | Non-default modes write runs/RESULTS_<mode>.json (harness/metrics.py:45-54), covered by tests/test_score.py:177, and ignored in .gitignore:6. Fit: Closes the W6 trap from ROBUSTNESS_AUDIT_R2.md. Weight: The earlier audit found the reproduce path overwrote the pin. Evidence: `harness/metrics.py:45`, `tests/test_score.py:177`, `.gitignore` |
| REPRO5 | Dependencies and environment | 8.5 | 9.0 | 2 | 8.8 | 1.5 | Stdlib Python 3.10+ (Makefile:3-4, CLAUDE.md), pytest only for tests (bin/check.sh:3). The Python version and the pytest need are not stated in the README. Fit: Fits a small offline study. Weight: Fewer moving parts make reproduction easy. Evidence: `Makefile:3`, `bin/check.sh:3` |
| REPRO6 | Live review runners | 7.0 | 7.5 | 2 | 7.3 | 3.0 | harness/run_gemini_reviews.py and harness/run_codex_reviews.py shell out to vendor CLIs; README.md:59-61 says scoring is offline. Not rerunnable without accounts. Fit: Documented honestly; re-running needs paid access. Weight: They produced the data but are not needed to reproduce the scores. Evidence: `harness/run_gemini_reviews.py`, `harness/run_codex_reviews.py`, `README.md:59` |

### Documentation and navigation

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| DOCS1 | README first screen | 7.5 | 7.5 | 5 | 7.5 | 2.5 | Question, why it matters, write-up link and headline findings in the first 49 lines (README.md:1-49). Breaks its own house style with 8 em dashes (README.md:17, 21-33; CLAUDE.md house rules), and the Status section has no round 3 and no date (README.md:76-83). Fit: Mostly serves a cold reader; the stale status undersells the newest work. Weight: The portfolio links to the repo; the README is the first thing read. Evidence: `README.md:1`, `README.md:17`, `README.md:76`, `CLAUDE.md` |
| DOCS2 | Repository map | 6.0 | 6.0 | 4 | 6.0 | 4.0 | 'What's here' (README.md:19-33) lists 7 items; it omits round2/, round3/, probes/, tests/, protocol/, Makefile, docs/FORKING_PATHS.md and ROBUSTNESS_AUDIT_R2.md. CLAUDE.md has a fuller layout but is aimed at agents. Fit: A reviewer cannot find the audit or round 3 from the README. Weight: Twelve top-level folders and files need a map. Evidence: `README.md:19`, `CLAUDE.md` |
| DOCS3 | Reproduce and check instructions | 7.0 | 7.5 | 4 | 7.3 | 3.0 | Three commands (README.md:53-57) work. The checks comment says bin/check.sh 'runs make verify' (README.md:66) but it also runs pytest first (bin/check.sh:6-7); make repro and make verify are not mentioned. Fit: Works, but hides the one-command gate. Weight: These are the commands a skeptic runs first. Evidence: `README.md:53`, `README.md:66`, `bin/check.sh:6`, `Makefile:6` |
| DOCS4 | Contributor and agent guide | 8.5 | 8.5 | 2 | 8.5 | 1.5 | CLAUDE.md states build commands, layout, house rules and invariants (frozen pre-registrations, never lint corpus snippets). Fit: Fits a solo research repo. Weight: It keeps future edits from breaking frozen records. Evidence: `CLAUDE.md` |
| DOCS5 | House style compliance | 6.0 | 7.0 | 2 | 6.5 | 4.0 | 8 em dashes in README.md and 7 in docs/FORKING_PATHS.md (published on Pages). The others (tests/test_round3.py:237, runs/human/PACKET.md) are a test and a run record. Fit: Small, visible inconsistency. Weight: CLAUDE.md sets a no-em-dash rule for user-facing text. Evidence: `README.md:17`, `docs/FORKING_PATHS.md:31`, `CLAUDE.md` |

### Published write-up and site

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| SITE1 | Write-up argument and prose | 8.5 | 9.0 | 5 | 8.8 | 1.5 | Plain-language box for non-specialists (docs/index.md:12-17), one claim per section, a table for each result (docs/index.md:91-95, 132-136), and an honest close. Long (240 lines) for a 9-minute read, and round 3 is absent. Fit: Carries the study's thesis well. Weight: It is the artifact the showcase links as 'Read it'. Evidence: `docs/index.md:12`, `docs/index.md:91`, `docs/index.md:212` |
| SITE2 | Write-up links and references | 6.5 | 7.0 | 3 | 6.8 | 3.5 | The 'pre-registration' link goes to the repo root, not the file (docs/index.md:60); 'its design is a note in the repo' has no link (docs/index.md:207-208); the byline link to '/' (docs/index.md:240) could not be checked offline. Fit: Weakens the 'check it yourself' promise. Weight: A reader who doubts a sentence should reach its source in one click. Evidence: `docs/index.md:60`, `docs/index.md:207`, `docs/index.md:240` |
| SITE3 | Site build and metadata | 8.0 | 8.5 | 3 | 8.3 | 2.0 | Jekyll config with baseurl and sitemap (docs/_config.yml), layout with canonical, Open Graph and Twitter tags (docs/_layouts/default.html:1-30). Live render not checked in this pass. Fit: Fits a single-article research site. Weight: Social cards and titles decide how the link looks when shared. Evidence: `docs/_config.yml`, `docs/_layouts/default.html` |
| SITE4 | What the site publishes | 8.0 | 8.0 | 2 | 8.0 | 2.0 | docs/ holds the write-up plus four research notes, all public by design (CLAUDE.md layout). The write-up carries an author contact card on purpose (docs/index.md:19-22). Fit: Matches the stated intent. Weight: Everything under docs/ goes live. Evidence: `docs/index.md:19`, `CLAUDE.md` |

### Showcase readiness

| # | Category | Craft | Fit | Weight | Score | Gap | Notes (with evidence) |
|---|---|---|---|---|---|---|---|
| SHOWCASE1 | Two-minute cold read | 7.5 | 8.0 | 5 | 7.8 | 2.5 | A reader gets the question, three results and the honesty move from README.md:1-49 and docs/index.md:6-17. The overclaims in the claims theme and the missing round 3 cost trust on a close read. Fit: Serves the portfolio goal once the claims are tight. Weight: This is the bar the portfolio sets. Evidence: `README.md:1`, `docs/index.md:6` |
| SHOWCASE2 | Repository hygiene | 8.5 | 8.5 | 2 | 8.5 | 1.5 | .gitignore covers caches and variant results (.gitignore:1-8); no stray temp files in the tree; the smoke snippet 001 is documented (corpus/MANIFEST.md:3-4). Fit: Fits. Weight: Stray files make a research repo look careless. Evidence: `.gitignore`, `corpus/MANIFEST.md:3` |
| SHOWCASE3 | License clarity | 8.0 | 8.0 | 2 | 8.0 | 2.0 | MIT LICENSE present; README.md:85-87 says code is MIT and prose is the author's. The corpus and review data have no stated terms. Fit: Clear for code, silent for data. Weight: Reuse terms matter for a public dataset. Evidence: `LICENSE`, `README.md:85` |
| SHOWCASE4 | Automated checks | 7.0 | 8.5 | 2 | 7.8 | 3.0 | No CI by explicit house rule (CLAUDE.md 'No GitHub Actions'); bin/check.sh is the local gate and passes. Fit: Fits the owner's rule; a visitor sees no badge. Weight: Checks keep the pin honest between edits. Evidence: `CLAUDE.md`, `bin/check.sh` |

## 3. Composite score (importance-weighted /100)

```
theme                              CRAFT/10  FIT/10    WEIGHT(Σraw)   contrib
─────────────────────────────────────────────────────────────────────────────
Claims and findings integrity (6 cats)     6.77    7.27      26 (24.8%)     17.50
Research design and statistics (5 cats)     7.47    7.84      19 (18.1%)     13.91
Reproducibility and engineering (6 cats)     8.21    8.71      19 (18.1%)     15.37
Documentation and navigation (5 cats)     6.97    7.21      17 (16.2%)     11.50
Published write-up and site (4 cats)     7.85    8.27      13 (12.4%)     10.03
Showcase readiness (4 cats)            7.68    8.18      11 (10.5%)      8.34
─────────────────────────────────────────────────────────────────────────────
Σraw weight = 105
Overall Craft /100 = 10 × Σ(wᵢ·craftᵢ) = 74.2
Overall Fit   /100 = 10 × Σ(wᵢ·fitᵢ)   = 78.4
OVERALL       /100 = (Craft + Fit) / 2 = 76.3
```

**OVERALL 76.3 / 100** (craft 74.2, fit 78.4).

Bars: OVERALL ≥ 85: not met. No craft or fit below 7: not met (claims.readme-claims, claims.writeup-claims, claims.hypothesis-coverage, claims.provenance, method.power, docs.repo-map, docs.house-style, site.writeup-links). Every weight-5 category at 8 or more: not met (claims.readme-claims, claims.writeup-claims, docs.readme-first, showcase.cold-read).

## 4. Top 10 highest-leverage gaps

| # | Gap | Category | Gap × weight | Estimated cost | Round target |
|---|---|---|---|---|---|
| 1 | Reword the three sentences to match the data and say so in the PR (authorship, anti-corr, gap-size). | claims.writeup-claims Write-up claims match the data | 20.0 | S | R1 |
| 2 | Needs new data; deferred to a future round (intervals, bigger-n). | method.power Sample size and uncertainty | 18.0 | L | deferred |
| 3 | Qualify best single and the anti-correlation wording; add the H4 line (qualified, h4-verdict). | claims.readme-claims README claims match the data | 17.5 | S | R1 |
| 4 | Add a dated status note to the manifest (29-30-note, status-current). | claims.provenance Answer-key provenance is consistent | 16.0 | S | R1 |
| 5 | Extend the map (all-listed). | docs.repo-map Repository map | 16.0 | S | R1 |
| 6 | Add the H4 line to the README (h4-readme). | claims.hypothesis-coverage Every pre-registered hypothesis reported | 13.5 | S | R1 |
| 7 | Fix style and status (house-style, status-dated). | docs.readme-first README first screen | 12.5 | S | R1 |
| 8 | Close the claims theme items (no-overclaim). | showcase.cold-read Two-minute cold read | 12.5 | S | R1 |
| 9 | Owner decides whether to add a dated erratum note (erratum). | claims.results-record Results record (RESULTS_model_only.md) | 12.0 | S | deferred |
| 10 | Rewrite the two sections (make-targets, check-accurate). | docs.repro-docs Reproduce and check instructions | 12.0 | S | R1 |

## 5. Sequenced plan to 10/10

- **Round 1 (this pass, text only, no code or data changes)**
  - Slot α: README. Qualify best single 27 as strict (28 lenient) and name the 3-defect margin; reword the Claude-Gemini claim to what the 12-cell sweep supports; add the H4 result; add round 3 to Status with its outcome and a date; extend the repo map to every top-level item; name `make repro` and `make verify`, Python 3.10+ and pytest; fix the check script description; remove the 8 em dashes. Closes claims.readme-claims (qualified, h4-verdict), claims.hypothesis-coverage, method.round3 (linked), docs.readme-first, docs.repo-map, docs.repro-docs, repro.deps.
  - Slot β: write-up (`docs/index.md`). Make authorship match `corpus/MANIFEST.md:32` (Claude agents generated and planted the corpus under the author's spec); soften "anti-correlated across every version" to the sweep result; quantify "the gaps are tiny"; point the pre-registration link at the file and link the follow-up design. Closes claims.writeup-claims and site.writeup-links. This is a published page, so the PR lists every changed sentence.
  - Slot γ: `corpus/MANIFEST.md` dated status note (reviews done, human pass reframed, the 30th defect `11-d5` added after reviews, which file is current); em dashes out of `docs/FORKING_PATHS.md`. Closes claims.provenance and docs.house-style.
- **Round 2 (after Round 1 merges; touches code, so owner sign-off first)**
  - Commit a sweep script that drives `harness/score.py` and prints the 12-cell grid in `docs/FORKING_PATHS.md` (method.forking-paths).
  - Pin the lenient and align outputs in `make verify` (repro.offline-repro).
  - Add a test for `harness/align_report.py` (repro.tests).
  - Name the matcher constants in `harness/score.py` without changing values (repro.code-quality).
  - Check the live Pages render on phone and desktop (site.site-build).
- **Deferred / out of scope**
  - method.power, method.corpus, method.prereg constants: need a new, larger round with new data; `round2/PRE_REGISTRATION_R2.md` already plans it.
  - claims.results-record: `runs/RESULTS_model_only.md` is a research record that CLAUDE.md says is never overwritten. Two sentences are stale (see section 7); fixing them is the owner's call.
  - site.writeup-prose round 3 postscript, site.publish-scope notes index, showcase.license data terms: owner decisions.
  - showcase.ci: no CI by house rule.
  - repro.live-runners: re-running needs paid model access.

## 6. Cost estimate

- Round 1: one worker, about 40k tokens, 30-45 minutes wall time, 10-15 minutes of owner review (mostly the write-up sentences). Expected OVERALL after Round 1: about 83-85.
- Round 2: one worker, about 40k tokens, 45-60 minutes, 15 minutes of review. Expected about 86-87.
- To 9.0+: needs the scaled round (new data, n ≥ 200 defects per the round 2 pre-registration). Weeks, not a polish pass.
- To 10/10: not cost-effective (see deferred list).

## 7. Open questions for human judgment

1. `runs/RESULTS_model_only.md:37` says H2 "flips on a single adjudication call", and `:45` says "the phi gaps between the top two pairs are 0.06-0.09". The later audits show the line-gap knob also flips H2, and the stemmed 30-defect gap is 0.27. Add a dated erratum note to the record, or leave it frozen and rely on `docs/FORKING_PATHS.md`?
2. The write-up said "I wrote 20 small, realistic Python functions". The manifest says Claude agents generated them. Round 1 changes the write-up to match the manifest. Please confirm the new wording reads in your voice.
3. Add a short round 3 postscript to the write-up? The README now carries it.
4. State terms for the corpus and review data (the MIT license covers code; README says the prose is yours)?
5. The write-up's contact card is public on purpose. Keep it?

## 8. Honesty checklist

- [x] Every CRAFT grade cites at least one specific piece of evidence
- [x] Every FIT grade cites the project objective it serves (or fails to serve)
- [x] Every WEIGHT has a one-line justification tied to the objectives (weights range 2-5)
- [x] OVERALL /100 is shown WITH its arithmetic and is NOT a round ten (76.3)
- [x] Zero forbidden filler phrases (grep run)
- [x] At least one weakness per theme that's not at 10/10
- [x] Calibrated against THIS project's stated bar, not generic best practices
- [x] No flattery without evidence
- [x] Plan includes both LOW-COST wins (Round 1) and HARD categories (deferred)
