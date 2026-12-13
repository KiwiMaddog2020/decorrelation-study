#!/usr/bin/env python3
"""Score round 4 and write round4/RESULTS.json and round4/RESULTS.md.

Usage: python3 round4/analyze.py [--root round4] [--boot 10000] [--perm 10000]
                                 [--seed 20261213]

Every review in ROOT/runs/full is scored with the existing harness (score.py via
metrics.py, nothing re-implemented) in the three round 3 modes. The analyses are
the ones fixed in round4/PRE_REGISTRATION_R4.md. The report text is generated
from the numbers. The script refuses to overwrite an existing results file whose
content differs; delete it by hand to regenerate on purpose.
"""
from __future__ import annotations
import argparse, importlib.util, itertools, json, pathlib, random, statistics, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
_spec = importlib.util.spec_from_file_location("r4_metrics", ROOT / "harness" / "metrics.py")
metrics = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(metrics)
score = metrics.score

TIERS = ["haiku", "sonnet", "opus", "fable"]
REVIEWS = [3, 4, 5, 6, 7]
R3_REVIEWS = [1, 2]
THEN_CLAUDE = "opus48_then"          # copy of the July round 1 Claude review
R1_RATERS = ["claude", "codex", "gemini"]  # round 1 rows, read from runs/full
MODES = {"original": (False, False), "headers": (True, False),
         "headers_described": (True, True)}
PRIMARY = "headers"
COVER_MIN_D = 1.0          # same thresholds as round 3
SAME_MAX_CI_HIGH = 2.0
ALPHA = 0.05               # permutation test, secondary


def rater(t, r):
    return f"{t}{r}"


# ---- small helpers ------------------------------------------------------------

def mask(v):
    return sum(1 << i for i, x in enumerate(v) if x)


def phi_or_none(x, y):
    if len(set(x)) < 2 or len(set(y)) < 2:
        return None
    return metrics.phi(x, y)


def mean(xs):
    xs = [x for x in xs if x is not None]
    return statistics.fmean(xs) if xs else None


def pct(sorted_vals, q):
    n = len(sorted_vals)
    return sorted_vals[min(n - 1, max(0, int(q * n)))]


def present(runs_dir, names):
    have, missing = [], {}
    for n in names:
        got = [s for s in metrics.IDS if (runs_dir / f"{s}.{n}.txt").exists()]
        if len(got) == len(metrics.IDS):
            have.append(n)
        elif got:
            missing[n] = [s for s in metrics.IDS if s not in got]
    return have, missing


def complete_tiers(raters, reviews):
    """tier -> list of complete reviews (raters) for that tier."""
    return {t: [rater(t, r) for r in reviews if rater(t, r) in raters] for t in TIERS}


def pairs_of(groups):
    same = [(a, b) for t in TIERS for a, b in itertools.combinations(groups[t], 2)]
    cross = [(a, b) for t, u in itertools.combinations(TIERS, 2)
             for a in groups[t] for b in groups[u]]
    return same, cross


def gain_of(va, vb):
    return sum(1 for x, y in zip(va, vb) if x or y) - max(sum(va), sum(vb))


def d_from(gain, same, cross):
    if not same or not cross:
        return None
    return (statistics.fmean(gain[p] for p in cross)
            - statistics.fmean(gain[p] for p in same))


def verdict(d, ci):
    if d is None or ci is None:
        return "not computable (missing reviews)"
    if d >= COVER_MIN_D and ci[0] > 0:
        return "tiers cover each other"
    if d < COVER_MIN_D and ci[1] < SAME_MAX_CI_HIGH:
        return "a second look is just as good"
    return "inconclusive at this sample size"


# ---- resampling ---------------------------------------------------------------

def _gains_on(vec, names, idx):
    """Pair gains for every pair of names on a resample idx of defect positions,
    with bit masks: position j of the resample is bit j."""
    m = {n: sum(1 << j for j, i in enumerate(idx) if vec[n][i]) for n in names}
    tot = {n: m[n].bit_count() for n in names}
    g = {}
    for a, b in itertools.combinations(names, 2):
        u = (m[a] | m[b]).bit_count()
        g[(a, b)] = g[(b, a)] = u - max(tot[a], tot[b])
    return g


def defect_bootstrap(vec, groups, n_def, boots, seed):
    same, cross = pairs_of(groups)
    if not same or not cross or boots <= 0:
        return None
    names = [n for t in TIERS for n in groups[t]]
    rng = random.Random(f"{seed}-defects")
    vals = []
    for _ in range(boots):
        idx = [rng.randrange(n_def) for _ in range(n_def)]
        vals.append(d_from(_gains_on(vec, names, idx), same, cross))
    vals.sort()
    return {"boots": boots, "ci95": [pct(vals, 0.025), pct(vals, 0.975)],
            "share_above_zero": sum(v > 0 for v in vals) / boots}


def two_way_bootstrap(vec, groups, n_def, boots, seed):
    """Resample defects with replacement and, within each tier, reviews with
    replacement. A same-tier pair whose two draws are the same review is left
    out (it would be a review paired with itself). A resample with no usable
    same-tier pair is skipped and counted."""
    names = [n for t in TIERS for n in groups[t]]
    if any(len(groups[t]) < 2 for t in TIERS) or boots <= 0:
        return None
    rng = random.Random(f"{seed}-twoway")
    vals, skipped = [], 0
    for _ in range(boots):
        idx = [rng.randrange(n_def) for _ in range(n_def)]
        draw = {t: [rng.choice(groups[t]) for _ in groups[t]] for t in TIERS}
        g = _gains_on(vec, names, idx)
        same = [(a, b) for t in TIERS for a, b in itertools.combinations(draw[t], 2) if a != b]
        cross = [(a, b) for t, u in itertools.combinations(TIERS, 2)
                 for a in draw[t] for b in draw[u]]
        if not same:
            skipped += 1
            continue
        vals.append(d_from(g, same, cross))
    vals.sort()
    return {"boots": boots, "used": len(vals), "skipped_no_same_pair": skipped,
            "ci95": [pct(vals, 0.025), pct(vals, 0.975)],
            "share_above_zero": sum(v > 0 for v in vals) / len(vals)}


def permutation_test(vec, groups, perms, seed):
    """Shuffle tier labels among the reviews (group sizes kept). Statistic S =
    mean cross-tier disagreement minus mean same-tier disagreement, where
    disagreement is the number of defects one review caught and the other did
    not. One-sided p: share of shuffles with S at least the observed one."""
    names = [n for t in TIERS for n in groups[t]]
    sizes = [len(groups[t]) for t in TIERS]
    if any(s < 2 for s in sizes) or perms <= 0:
        return None
    m = {n: mask(vec[n]) for n in names}
    dis = {(a, b): (m[a] ^ m[b]).bit_count() for a in names for b in names}

    def stat(gs):
        same = [dis[a, b] for g in gs for a, b in itertools.combinations(g, 2)]
        cross = [dis[a, b] for g, h in itertools.combinations(gs, 2) for a in g for b in h]
        return statistics.fmean(cross) - statistics.fmean(same)

    obs = stat([groups[t] for t in TIERS])
    rng = random.Random(f"{seed}-perm")
    ge = 0
    for _ in range(perms):
        sh = names[:]
        rng.shuffle(sh)
        gs, k = [], 0
        for s in sizes:
            gs.append(sh[k:k + s]); k += s
        if stat(gs) >= obs - 1e-12:
            ge += 1
    return {"perms": perms, "observed_S": obs, "p_one_sided": (ge + 1) / (perms + 1),
            "alpha": ALPHA, "tier_labels_carry_information": (ge + 1) / (perms + 1) < ALPHA}


def two_review_subsamples(vec, groups):
    """D for every way of keeping exactly two reviews per tier: what a round 3
    sized study would have seen from these reviews."""
    if any(len(groups[t]) < 2 for t in TIERS):
        return None
    names = [n for t in TIERS for n in groups[t]]
    gain = {}
    for a, b in itertools.combinations(names, 2):
        gain[(a, b)] = gain[(b, a)] = gain_of(vec[a], vec[b])
    ds = []
    for choice in itertools.product(*[list(itertools.combinations(groups[t], 2)) for t in TIERS]):
        g = dict(zip(TIERS, [list(c) for c in choice]))
        same, cross = pairs_of(g)
        ds.append(d_from(gain, same, cross))
    ds.sort()
    return {"n_subsamples": len(ds), "min": ds[0], "median": statistics.median(ds),
            "max": ds[-1], "share_at_least_cover_bar": sum(d >= COVER_MIN_D for d in ds) / len(ds),
            "share_below_zero": sum(d < 0 for d in ds) / len(ds)}


# ---- one mode -----------------------------------------------------------------

def pair_table(vec, pairs):
    out = []
    for a, b in pairs:
        out.append({"a": a, "b": b,
                    "union": sum(1 for x, y in zip(vec[a], vec[b]) if x or y),
                    "gain": gain_of(vec[a], vec[b]),
                    "phi": phi_or_none(vec[a], vec[b]),
                    "disagree": sum(1 for x, y in zip(vec[a], vec[b]) if x != y)})
    return out


def summarize(tab):
    return {"n_pairs": len(tab), "mean_union": mean([p["union"] for p in tab]),
            "mean_gain": mean([p["gain"] for p in tab]),
            "mean_phi": mean([p["phi"] for p in tab]),
            "phi_undefined": sum(p["phi"] is None for p in tab),
            "mean_disagree": mean([p["disagree"] for p in tab])}


def block(vec, groups, n_def, boots, perms, seed, full=True):
    same, cross = pairs_of(groups)
    st, ct = pair_table(vec, same), pair_table(vec, cross)
    gain = {(p["a"], p["b"]): p["gain"] for p in st + ct}
    d = d_from(gain, same, cross)
    out = {"groups": groups, "same_tier": summarize(st), "cross_tier": summarize(ct),
           "gain_difference_cross_minus_same": d,
           "phi_difference_same_minus_cross": (
               None if summarize(st)["mean_phi"] is None or summarize(ct)["mean_phi"] is None
               else summarize(st)["mean_phi"] - summarize(ct)["mean_phi"]),
           "defect_bootstrap": defect_bootstrap(vec, groups, n_def, boots, seed)}
    db = out["defect_bootstrap"]
    out["verdict_defect_interval"] = verdict(d, db["ci95"] if db else None)
    if full:
        tw = two_way_bootstrap(vec, groups, n_def, boots, seed)
        out["two_way_bootstrap"] = tw
        out["verdict_two_way_interval"] = verdict(d, tw["ci95"] if tw else None)
        out["permutation_test"] = permutation_test(vec, groups, perms, seed)
        out["two_review_subsamples"] = two_review_subsamples(vec, groups)
        out["same_tier_pairs"], out["cross_tier_pairs"] = st, ct
    return out


def four_tier_unions(vec, groups, n_def):
    if any(not groups[t] for t in TIERS):
        return None
    res = []
    for members in itertools.product(*[groups[t] for t in TIERS]):
        u = sum(1 for i in range(n_def) if any(vec[m][i] for m in members))
        best = max(sum(vec[m]) for m in members)
        res.append((u, best, u - best))
    return {"n_choices": len(res),
            "union": {"min": min(r[0] for r in res), "mean": statistics.fmean(r[0] for r in res),
                      "max": max(r[0] for r in res)},
            "gain": {"min": min(r[2] for r in res), "mean": statistics.fmean(r[2] for r in res),
                     "max": max(r[2] for r in res)},
            "share_union_30": sum(r[0] == n_def for r in res) / len(res)}


def analyze_mode(root, fh, de, boots, perms, seed):
    runs4 = root / "runs" / "full"
    r4_names = [rater(t, r) for t in TIERS for r in REVIEWS]
    r4, r4_missing = present(runs4, r4_names)
    then_c, _ = present(runs4, [THEN_CLAUDE])
    r3_dir = ROOT / "round3" / "runs" / "full"
    r3, _ = present(r3_dir, [rater(t, r) for t in TIERS for r in R3_REVIEWS])
    r1_dir = ROOT / "runs" / "full"
    r1, _ = present(r1_dir, R1_RATERS)

    c4 = metrics.compute(runs4, r4 + then_c, fh, de) if r4 + then_c else None
    c3 = metrics.compute(r3_dir, r3, fh, de) if r3 else None
    c1 = metrics.compute(r1_dir, r1, fh, de) if r1 else None
    ids = metrics.compute(r1_dir, [], fh, de)["all_ids"]
    n = len(ids)
    vec, caught, fp, cand = {}, {}, {}, {}
    for c, prefix in ((c4, ""), (c3, ""), (c1, "r1_")):
        if not c:
            continue
        assert c["all_ids"] == ids
        for r in c["raters"]:
            vec[prefix + r] = c["vec"][r]
            caught[prefix + r] = c["caught"][r]
            fp[prefix + r] = c["fp"][r]
            cand[prefix + r] = len(c["cand"][r])
    type_of = metrics.compute(r1_dir, [], fh, de)["type_of"]
    types = sorted(set(type_of.values()))

    per = {r: {"caught": len(caught[r]), "caught_ids": sorted(caught[r]),
               "false_positives_clean": fp[r], "candidates_defective": cand[r],
               "by_type": {t: sum(1 for d in ids if type_of[d] == t and d in caught[r])
                           for t in types}} for r in vec}

    g4 = complete_tiers(r4, REVIEWS)
    g3 = complete_tiers(r3, R3_REVIEWS)
    gp = {t: g3[t] + g4[t] for t in TIERS}
    tiers = {}
    for t in TIERS:
        cs = [per[r]["caught"] for r in g4[t]]
        tiers[t] = {"reviews": len(cs), "mean_caught": mean(cs),
                    "min": min(cs) if cs else None, "max": max(cs) if cs else None,
                    "mean_fp_clean": mean([per[r]["false_positives_clean"] for r in g4[t]]),
                    "round3_caught": [per[r]["caught"] for r in g3[t]]}
        # per-defect catch rate for this tier, round 4 reviews only
        tiers[t]["catch_rate_by_defect"] = {
            d: (sum(vec[r][i] for r in g4[t]) / len(g4[t]) if g4[t] else None)
            for i, d in enumerate(ids)}

    primary_block = block(vec, g4, n, boots, perms, seed, full=True)
    pooled_block = block(vec, gp, n, boots, perms, seed, full=False) if all(g3[t] for t in TIERS) else None

    all4 = [r for t in TIERS for r in g4[t]]
    missed_all = [d for i, d in enumerate(ids) if all4 and not any(vec[r][i] for r in all4)]
    missed_most = {d: sum(1 - vec[r][i] for r in all4) for i, d in enumerate(ids)
                   if all4 and sum(1 - vec[r][i] for r in all4) >= len(all4) / 2}

    # then rows: round 1 families (and the July Claude copy) against today's tiers
    then = None
    if c1:
        r1v = {r: vec["r1_" + r] for r in r1}
        fam_pairs = []
        for a, b in itertools.combinations(r1, 2):
            fam_pairs.append({"a": a, "b": b, "phi": phi_or_none(r1v[a], r1v[b]),
                              "gain": gain_of(r1v[a], r1v[b]),
                              "union": sum(1 for x, y in zip(r1v[a], r1v[b]) if x or y)})
        u3 = sum(1 for i in range(n) if any(r1v[r][i] for r in r1))
        best3 = max(sum(r1v[r]) for r in r1)
        vs = {}
        for r in r1:
            for t in TIERS:
                phis = [phi_or_none(r1v[r], vec[x]) for x in g4[t]]
                vs.setdefault(r, {})[t] = mean(phis)
        then = {"round1_caught": {r: sum(r1v[r]) for r in r1},
                "round1_family_pairs": fam_pairs,
                "round1_mean_family_pair_phi": mean([p["phi"] for p in fam_pairs]),
                "round1_mean_family_pair_gain": mean([p["gain"] for p in fam_pairs]),
                "round1_three_family_union": u3, "round1_best_single": best3,
                "round1_three_family_gain": u3 - best3,
                "mean_phi_round1_row_vs_round4_tier": vs,
                "round4_cross_tier_mean_phi": primary_block["cross_tier"]["mean_phi"],
                "round4_cross_tier_mean_gain": primary_block["cross_tier"]["mean_gain"]}

    return {"n_defects": n, "defect_ids": ids, "raters": per, "tiers": tiers,
            "round4": primary_block, "pooled_round3_round4": pooled_block,
            "four_tier_unions": four_tier_unions(vec, g4, n),
            "missed_by_every_round4_review": missed_all,
            "missed_by_at_least_half_of_round4_reviews": missed_most,
            "then": then, "incomplete_round4_reviews": r4_missing,
            "defect_types": {t: sum(1 for x in type_of.values() if x == t) for t in types}}


# ---- report -------------------------------------------------------------------

def f(x, nd=2):
    if x is None:
        return "n/a"
    if isinstance(x, float):
        return f"{x:.{nd}f}"
    return str(x)


def render_md(res):
    L = ["# Round 4 results", "",
         "Generated by `round4/analyze.py` from the scored reviews. Do not edit by hand.",
         "Pre-registration: `round4/PRE_REGISTRATION_R4.md`. Discussion: `round4/RESULT.md`.", ""]
    for mode, m in res["modes"].items():
        tag = " (primary)" if mode == PRIMARY else ""
        N = m["n_defects"]
        b = m["round4"]
        L += [f"## Mode: {mode}{tag}", ""]
        if m["incomplete_round4_reviews"]:
            L += ["Incomplete reviews (left out): " + "; ".join(
                f"{r} missing {', '.join(s)}" for r, s in m["incomplete_round4_reviews"].items()), ""]
        L += ["### Per tier (round 4 reviews)", "",
              f"| tier | reviews | mean caught of {N} | min | max | mean false positives on 4 clean | round 3 reviews |",
              "|---|---|---|---|---|---|---|"]
        for t, s in m["tiers"].items():
            L.append(f"| {t} | {s['reviews']} | {f(s['mean_caught'], 1)} | {f(s['min'])} | "
                     f"{f(s['max'])} | {f(s['mean_fp_clean'], 1)} | "
                     f"{', '.join(map(str, s['round3_caught'])) or 'n/a'} |")
        L += ["", "### Per review", "",
              f"| review | caught of {N} | false positives on 4 clean | candidates on defective | "
              + " | ".join(f"{t} ({k})" for t, k in m["defect_types"].items()) + " |",
              "|---" * (4 + len(m["defect_types"])) + "|"]
        for r, p in m["raters"].items():
            L.append(f"| {r} | {p['caught']} | {p['false_positives_clean']} | "
                     f"{p['candidates_defective']} | "
                     + " | ".join(str(v) for v in p["by_type"].values()) + " |")
        s, c = b["same_tier"], b["cross_tier"]
        L += ["", "Rows starting `r1_` are the round 1 (July 2026) reviews; rows ending in 1 or 2 are "
              "round 3 (November 2026); `opus48_then` is the July Claude review copied for continuity.",
              "", "### Pairs of round 4 reviews", "",
              "| pairs | n | mean union | mean gain over better single | mean phi (undefined) | mean disagreements |",
              "|---|---|---|---|---|---|"]
        for name, x in (("same tier", s), ("cross tier", c)):
            L.append(f"| {name} | {x['n_pairs']} | {f(x['mean_union'])} | {f(x['mean_gain'])} | "
                     f"{f(x['mean_phi'], 3)} ({x['phi_undefined']}) | {f(x['mean_disagree'])} |")
        L += ["", f"Gain difference D (cross minus same): {f(b['gain_difference_cross_minus_same'])} defects.",
              f"Phi difference (same minus cross): {f(b['phi_difference_same_minus_cross'], 3)}."]
        tw, db = b.get("two_way_bootstrap"), b["defect_bootstrap"]
        if tw:
            L.append(f"Two-way bootstrap (defects and reviews, {tw['used']} of {tw['boots']} resamples used, "
                     f"{tw['skipped_no_same_pair']} skipped): 95% interval {f(tw['ci95'][0])} to "
                     f"{f(tw['ci95'][1])}; share above zero {tw['share_above_zero']:.3f}.")
        if db:
            L.append(f"Defect-only bootstrap ({db['boots']} resamples, as in round 3): 95% interval "
                     f"{f(db['ci95'][0])} to {f(db['ci95'][1])}; share above zero {db['share_above_zero']:.3f}.")
        L += [f"Outcome under the round 3 rule, two-way interval (primary): **{b.get('verdict_two_way_interval', 'n/a')}**.",
              f"Outcome under the round 3 rule, defect-only interval: **{b['verdict_defect_interval']}**.", ""]
        pt = b.get("permutation_test")
        if pt:
            L.append(f"Tier-label permutation test ({pt['perms']} shuffles): observed S = "
                     f"{f(pt['observed_S'], 3)} disagreements, one-sided p = {pt['p_one_sided']:.4f}; "
                     f"tier labels carry information at alpha {pt['alpha']}: "
                     f"**{'yes' if pt['tier_labels_carry_information'] else 'no'}**.")
        ss = b.get("two_review_subsamples")
        if ss:
            L.append(f"Round 3 sized subsamples (two reviews per tier, all {ss['n_subsamples']} choices): "
                     f"D from {f(ss['min'])} to {f(ss['max'])}, median {f(ss['median'])}; share at or above "
                     f"the 1.0 bar {ss['share_at_least_cover_bar']:.3f}; share below zero {ss['share_below_zero']:.3f}.")
        pb = m["pooled_round3_round4"]
        if pb:
            pdb = pb["defect_bootstrap"]
            L.append(f"Pooled round 3 and round 4 (secondary, seven reviews per tier): D = "
                     f"{f(pb['gain_difference_cross_minus_same'])}, defect-only 95% interval "
                     f"{f(pdb['ci95'][0])} to {f(pdb['ci95'][1])}; same-tier mean phi "
                     f"{f(pb['same_tier']['mean_phi'], 3)}, cross-tier {f(pb['cross_tier']['mean_phi'], 3)}.")
        u = m["four_tier_unions"]
        if u:
            L += ["", f"All four tiers together, one round 4 review each ({u['n_choices']} choices): union "
                  f"{u['union']['min']} to {u['union']['max']} (mean {f(u['union']['mean'])}), gain over the "
                  f"best member {u['gain']['min']} to {u['gain']['max']} (mean {f(u['gain']['mean'])}); "
                  f"share reaching {N} of {N}: {u['share_union_30']:.3f}."]
        L += ["", f"Missed by every round 4 review: {', '.join(m['missed_by_every_round4_review']) or 'none'}.",
              "Missed by at least half of the round 4 reviews: " + (", ".join(
                  f"{d} ({k})" for d, k in m["missed_by_at_least_half_of_round4_reviews"].items()) or "none") + "."]
        t = m["then"]
        if t:
            L += ["", "### Then rows (round 1, July 2026; read only)", "",
                  "Round 1 caught: " + ", ".join(f"{r} {k}" for r, k in t["round1_caught"].items())
                  + f". Three-family union {t['round1_three_family_union']}, best single "
                  f"{t['round1_best_single']}, gain {t['round1_three_family_gain']}.",
                  "Round 1 family pairs: " + ", ".join(
                      f"{p['a']}+{p['b']} phi {f(p['phi'], 3)}, gain {p['gain']}" for p in t["round1_family_pairs"])
                  + f". Mean phi {f(t['round1_mean_family_pair_phi'], 3)}, mean gain "
                  f"{f(t['round1_mean_family_pair_gain'])}; round 4 cross-tier mean phi "
                  f"{f(t['round4_cross_tier_mean_phi'], 3)}, mean gain {f(t['round4_cross_tier_mean_gain'])}.",
                  "Mean phi of each round 1 review with each round 4 tier: " + "; ".join(
                      f"{r}: " + ", ".join(f"{tt} {f(v, 3)}" for tt, v in d.items())
                      for r, d in t["mean_phi_round1_row_vs_round4_tier"].items()) + "."]
        L.append("")
    L += ["## What this sample can and cannot support", "",
          "- 30 planted defects, one model family, five round 4 reviews per tier. One defect is about "
          "3 percentage points.",
          "- Reviews sit near the ceiling, which caps the gain any pair can show. The planning "
          "simulation (round4/plan_reps.py) expected D near 0.1 even with tier-specific catch rates.",
          "- Pairs share members and are not independent; the two-way bootstrap and the permutation "
          "test resample at the review level for that reason.",
          "- The round 1 rows are other model versions, one snippet per call, scored here with the same "
          "scorer; they mix a model change with a format change.", ""]
    return "\n".join(L)


def write_once(path: pathlib.Path, text: str):
    if path.exists() and path.read_text() != text:
        sys.exit(f"refusing to overwrite {path} (content differs); delete it by hand to regenerate")
    path.write_text(text)


def run(root, boots, perms, seed):
    if score._STEM:
        sys.exit("SCORE_STEM=1 is set; round 4 uses the strict word matcher. Unset it.")
    res = {"primary_mode": PRIMARY, "seed": seed, "modes": {}}
    for mode, (fh, de) in MODES.items():
        res["modes"][mode] = analyze_mode(root, fh, de, boots, perms, seed)
    write_once(root / "RESULTS.json", json.dumps(res, indent=2) + "\n")
    write_once(root / "RESULTS.md", render_md(res))
    return res


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", type=pathlib.Path, default=HERE)
    ap.add_argument("--boot", type=int, default=10000)
    ap.add_argument("--perm", type=int, default=10000)
    ap.add_argument("--seed", type=int, default=20261213)
    a = ap.parse_args(argv)
    res = run(a.root, a.boot, a.perm, a.seed)
    b = res["modes"][PRIMARY]["round4"]
    print(f"primary ({PRIMARY}) D = {f(b['gain_difference_cross_minus_same'])}: "
          f"{b.get('verdict_two_way_interval')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
