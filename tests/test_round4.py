"""Round 4 tooling: prompt builder, planning simulation and analysis. Everything
is written under pytest's tmp_path; nothing is written inside the repo."""
from __future__ import annotations
import json, pathlib, re, shutil

import pytest

from conftest import ROOT, load

IDS = [f"{i:02d}" for i in range(1, 21)]
CURRENT_IDS = {"haiku": "claude-haiku-5-5", "sonnet": "claude-sonnet-5-5",
               "opus": "claude-opus-5-5", "fable": "claude-fable-5-2"}


@pytest.fixture(scope="module")
def bp():
    return load("round4/build_prompts.py", "t_r4_build")


@pytest.fixture(scope="module")
def r3bp():
    return load("round3/build_prompts.py", "t_r3_build_for_r4")


@pytest.fixture
def an(monkeypatch):
    for var in ("SCORE_STEM", "SCORE_HEADERS", "SCORE_DESCRIBED"):
        monkeypatch.delenv(var, raising=False)
    return load("round4/analyze.py", "t_r4_analyze")


# ---- model ids ----------------------------------------------------------------

def test_model_ids_are_current(bp):
    assert bp.TIERS == CURRENT_IDS
    assert bp.AGENT_MODEL == {t: t for t in CURRENT_IDS}


def test_round3_ids_match_round4(bp, r3bp):
    # Round 3 used the same ids; nothing in its harness is stale.
    assert r3bp.TIERS == bp.TIERS


# ---- build_prompts --------------------------------------------------------------

def test_build_is_deterministic(bp, tmp_path):
    a = bp.build(tmp_path / "a")
    b = bp.build(tmp_path / "b")
    strip = lambda m: [{k: v for k, v in p.items()} for p in m["prompts"]]
    assert strip(a) == strip(b)
    assert bp.build(tmp_path / "c", seed=7)["prompts"] != a["prompts"]


def test_partitions_cover_and_differ_from_round3(bp, r3bp, tmp_path):
    m = bp.build(tmp_path)
    parts = {}
    for p in m["prompts"]:
        assert len(p["snippet_ids"]) == 5
        parts.setdefault(p["review"], []).append(frozenset(p["snippet_ids"]))
    assert sorted(parts) == [3, 4, 5, 6, 7]
    keys = set()
    for rev, batches in parts.items():
        assert sorted(s for b in batches for s in b) == IDS
        keys.add(frozenset(batches))
    assert len(keys) == 5
    r3 = {frozenset(frozenset(b) for b in v) for v in r3bp.partitions(r3bp.DEFAULT_SEED).values()}
    assert not keys & r3


def test_manifest_lists_all_calls(bp, tmp_path):
    m = bp.build(tmp_path)
    assert len(m["calls"]) == 80
    for t in CURRENT_IDS:
        assert sum(c["tier"] == t for c in m["calls"]) == 20
    for c in m["calls"]:
        assert c["requested_model"] == CURRENT_IDS[c["tier"]]
        assert c["rater"] == f"{c['tier']}{c['review']}"
        assert c["answer_path"] == f"raw/{c['tier']}__{c['call_id']}.txt"
        assert (tmp_path / c["prompt_path"]).exists()
        assert (tmp_path / c["helper_prompt_path"]).exists()


def test_prompts_reuse_round3_text(bp, r3bp, tmp_path):
    m = bp.build(tmp_path)
    for p in m["prompts"]:
        assert (tmp_path / p["prompt_path"]).read_text() == r3bp.build_prompt(p["snippet_ids"], tmp_path)
        for sid, rel in zip(p["snippet_ids"], p["snippet_paths"]):
            assert (tmp_path / rel).read_text() == (ROOT / "corpus" / "snippets" / f"{sid}.py").read_text()


def test_helper_prompt_names_only_its_files(bp, tmp_path):
    m = bp.build(tmp_path)
    for c in m["calls"]:
        text = (tmp_path / c["helper_prompt_path"]).read_text()
        paths = re.findall(r"(/\S+\.txt)", text)
        assert paths == [str(tmp_path / c["prompt_path"]), str(tmp_path / c["answer_path"])]


LEAKS = ["planted", "truth", "decorrelat", "answer key", "kiwimaddog", "github",
         "trutina", "corpus", "experiment", "study", "round", "tier", "model",
         "haiku", "sonnet", "opus", "fable", "score"]


@pytest.mark.parametrize("word", LEAKS)
def test_helper_prompt_has_no_leaks(bp, tmp_path, word):
    m = bp.build(tmp_path)
    for c in m["calls"]:
        text = (tmp_path / c["helper_prompt_path"]).read_text().replace(str(tmp_path), "RUN")
        text = re.sub(r"RUN/\S+", "PATH", text).lower()
        assert word not in text


# ---- plan_reps ------------------------------------------------------------------

def test_plan_reps_reads_round3_rates():
    pr = load("round4/plan_reps.py", "t_r4_plan")
    ids, null, shrunk = pr.r3_rates()
    assert len(ids) == 30
    for t in pr.TIERS:
        assert all(0 <= shrunk[t][d] <= 1 for d in ids)
        assert null[t] == null["haiku"]


# ---- analyze --------------------------------------------------------------------

def groups_of(vecs):
    return {t: [n for n in vecs if n.startswith(t)] for t in ("haiku", "sonnet", "opus", "fable")}


def test_permutation_detects_tier_structure(an):
    # Each tier misses its own block of defects; reviews within a tier agree.
    vec = {}
    for k, t in enumerate(an.TIERS):
        for r in an.REVIEWS:
            vec[f"{t}{r}"] = [0 if k * 5 <= i < k * 5 + 5 else 1 for i in range(30)]
    g = groups_of(vec)
    pt = an.permutation_test(vec, g, 500, 1)
    assert pt["tier_labels_carry_information"] and pt["p_one_sided"] < 0.01
    blk = an.block(vec, g, 30, 300, 300, 1)
    assert blk["gain_difference_cross_minus_same"] == 5.0
    assert blk["verdict_two_way_interval"] == "tiers cover each other"


def test_identical_reviews_give_no_gain(an):
    vec = {f"{t}{r}": [1] * 25 + [0] * 5 for t in an.TIERS for r in an.REVIEWS}
    blk = an.block(vec, groups_of(vec), 30, 200, 200, 1)
    assert blk["gain_difference_cross_minus_same"] == 0
    assert blk["verdict_two_way_interval"] == "a second look is just as good"
    assert not blk["permutation_test"]["tier_labels_carry_information"]
    assert blk["two_review_subsamples"]["n_subsamples"] == 10 ** 4


def test_two_way_bootstrap_is_seeded_and_skips(an):
    vec = {f"{t}{r}": [(i * (r + 1) + len(t)) % 3 != 0 for i in range(30)]
           for t in an.TIERS for r in an.REVIEWS}
    vec = {k: [int(x) for x in v] for k, v in vec.items()}
    g = groups_of(vec)
    a = an.two_way_bootstrap(vec, g, 30, 300, 5)
    b = an.two_way_bootstrap(vec, g, 30, 300, 5)
    assert a == b and a["used"] + a["skipped_no_same_pair"] == 300
    two = {t: g[t][:2] for t in g}
    c = an.two_way_bootstrap(vec, two, 30, 400, 5)
    assert c["skipped_no_same_pair"] > 0   # both draws hit one review in every tier


@pytest.mark.parametrize("d,ci,want", [
    (1.2, [0.1, 2.5], "tiers cover each other"),
    (0.1, [-0.2, 0.4], "a second look is just as good"),
    (0.5, [-0.5, 2.5], "inconclusive at this sample size"),
    (None, None, "not computable (missing reviews)"),
])
def test_decision_rule(an, d, ci, want):
    assert an.verdict(d, ci) == want


def test_analyze_end_to_end_and_refuses_overwrite(an, tmp_path):
    # Round 3 reviews stand in for round 4 ones: review 1 -> 3, 5, 7; 2 -> 4, 6.
    full = tmp_path / "runs" / "full"
    full.mkdir(parents=True)
    src = ROOT / "round3" / "runs" / "full"
    for t in an.TIERS:
        for r in an.REVIEWS:
            for sid in IDS:
                shutil.copy(src / f"{sid}.{t}{1 if r % 2 else 2}.txt", full / f"{sid}.{t}{r}.txt")
    res = an.run(tmp_path, 200, 200, 3)
    m = res["modes"]["headers"]
    assert m["tiers"]["opus"]["mean_caught"] == 23
    assert m["tiers"]["fable"]["round3_caught"] == [27, 25]
    assert m["then"]["round1_caught"]["gemini"] >= 27
    assert m["four_tier_unions"]["n_choices"] == 625
    assert m["pooled_round3_round4"]["same_tier"]["n_pairs"] == 4 * 21
    assert (tmp_path / "RESULTS.md").exists()
    an.run(tmp_path, 200, 200, 3)          # identical content: allowed
    with pytest.raises(SystemExit):
        an.run(tmp_path, 200, 200, 4)      # different content: refused


def test_analyze_leaves_out_incomplete_review(an, tmp_path):
    full = tmp_path / "runs" / "full"
    full.mkdir(parents=True)
    src = ROOT / "round3" / "runs" / "full"
    for t in an.TIERS:
        for r in an.REVIEWS:
            for sid in IDS:
                if (t, r, sid) == ("sonnet", 5, "07"):
                    continue
                shutil.copy(src / f"{sid}.{t}{1 if r % 2 else 2}.txt", full / f"{sid}.{t}{r}.txt")
    res = an.run(tmp_path, 100, 100, 3)
    m = res["modes"]["headers"]
    assert m["incomplete_round4_reviews"] == {"sonnet5": ["07"]}
    assert m["tiers"]["sonnet"]["reviews"] == 4
    assert m["round4"]["same_tier"]["n_pairs"] == 3 * 10 + 6
