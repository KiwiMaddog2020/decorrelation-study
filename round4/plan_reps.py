#!/usr/bin/env python3
"""Planning simulation for round 4: how many reviews per tier?

Usage: python3 round4/plan_reps.py [--sims 2000] [--seed 20261213]

Uses only published round 3 data (round3/RESULTS.json, primary mode). It makes
no model call and reads no round 4 answer. For each tier and defect it estimates
a catch probability, shrunk toward the all-tier rate for that defect:

    p[t][d] = (caught by tier t in its 2 reviews + 2 * pooled rate[d]) / (2 + 2)

then simulates k independent reviews per tier (k = 2..7) and records the gain
difference D (mean cross-tier pair gain minus mean same-tier pair gain), under
two worlds:
  null:   every tier has the pooled rate (tiers are exchangeable)
  shrunk: the tier-specific shrunk rates above
It prints the spread of D (standard deviation and 2.5/97.5 percentiles) for each
k. The rule for choosing k is written in round4/PRE_REGISTRATION_R4.md.
Stdlib only, deterministic for a given seed.
"""
from __future__ import annotations
import argparse, itertools, json, pathlib, random, statistics, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TIERS = ["haiku", "sonnet", "opus", "fable"]


def r3_rates():
    res = json.loads((ROOT / "round3" / "RESULTS.json").read_text())
    m = res["modes"][res["primary_mode"]]
    ids = sorted({d for r in m["raters"].values() for d in r["caught_ids"]}
                 | set(m["missed_by_every_round3_review"]))
    assert len(ids) == m["n_defects"], (len(ids), m["n_defects"])
    cnt = {t: {d: sum(d in m["raters"][f"{t}{r}"]["caught_ids"] for r in (1, 2))
               for d in ids} for t in TIERS}
    pooled = {d: sum(cnt[t][d] for t in TIERS) / 8 for d in ids}
    shrunk = {t: {d: (cnt[t][d] + 2 * pooled[d]) / 4 for d in ids} for t in TIERS}
    null = {t: dict(pooled) for t in TIERS}
    return ids, null, shrunk


def gain(a, b):
    return sum(x or y for x, y in zip(a, b)) - max(sum(a), sum(b))


def sim_d(rng, ids, p, k):
    vec = {(t, i): [1 if rng.random() < p[t][d] else 0 for d in ids]
           for t in TIERS for i in range(k)}
    same = [gain(vec[t, i], vec[t, j]) for t in TIERS
            for i, j in itertools.combinations(range(k), 2)]
    cross = [gain(vec[t, i], vec[u, j]) for t, u in itertools.combinations(TIERS, 2)
             for i in range(k) for j in range(k)]
    return statistics.fmean(cross) - statistics.fmean(same)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sims", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=20261213)
    a = ap.parse_args(argv)
    ids, null, shrunk = r3_rates()
    print("| world | k reviews per tier | calls | mean D | sd D | 2.5% | 97.5% |")
    print("|---|---|---|---|---|---|---|")
    for name, p in (("null", null), ("shrunk", shrunk)):
        for k in range(2, 8):
            rng = random.Random(f"{a.seed}-{name}-{k}")
            ds = sorted(sim_d(rng, ids, p, k) for _ in range(a.sims))
            lo, hi = ds[int(0.025 * a.sims)], ds[int(0.975 * a.sims) - 1]
            print(f"| {name} | {k} | {16 * k} | {statistics.fmean(ds):.3f} | "
                  f"{statistics.pstdev(ds):.3f} | {lo:.2f} | {hi:.2f} |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
