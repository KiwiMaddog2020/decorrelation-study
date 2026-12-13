#!/usr/bin/env python3
"""Build the round 4 review prompts and the call manifest.

Usage: python3 round4/build_prompts.py --out DIR [--seed 20261213]

Round 4 repeats the round 3 procedure (amended form: one file per snippet, five
snippets per call, the same wrapper text) with five new reviews per tier,
numbered 3 to 7 so they never clash with round 3's reviews 1 and 2. Each review
gets its own seeded random partition of the 20 snippets into four batches of
five; every partition differs from the others and from both round 3 partitions.
The prompt text comes from round3/build_prompts.py unchanged. Writes
DIR/prompts/r{3..7}-b{1..4}.txt, DIR/files/snippet-NN.txt, DIR/manifest.json and
DIR/helper_prompts/<tier>__<call_id>.txt (the exact text sent to each helper).
Nothing here calls a model. Stdlib only.
"""
from __future__ import annotations
import argparse, importlib.util, json, pathlib, random, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
_spec = importlib.util.spec_from_file_location("r3_build", ROOT / "round3" / "build_prompts.py")
r3 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(r3)

IDS = r3.IDS
BATCH_SIZE = r3.BATCH_SIZE
REVIEWS = (3, 4, 5, 6, 7)
DEFAULT_SEED = 20261213
# Rater tier name -> requested model id (current as of 2026-12-13).
TIERS = {
    "haiku": "claude-haiku-5-5",
    "sonnet": "claude-sonnet-5-5",
    "opus": "claude-opus-5-5",
    "fable": "claude-fable-5-2",
}
# Agent tool model override for each tier.
AGENT_MODEL = {"haiku": "haiku", "sonnet": "sonnet", "opus": "opus", "fable": "fable"}

HELPER = """\
Do exactly this and nothing else:

1. Use the Read tool to read the prompt file: {prompt}
2. Follow that prompt. It lists five snippet files; read each of them once with
   the Read tool. Read no other file.
3. Use the Write tool once to save your reply to that prompt, verbatim and with
   nothing added, to: {answer}
4. Then end your turn with the single word: done

Use no tools other than Read (on the files named above) and that single Write.
Do not run code, search, list directories, or open any other file.
"""


def key(batches):
    return frozenset(frozenset(b) for b in batches)


def partitions(seed: int) -> dict[int, list[list[str]]]:
    """One seeded partition per review, all different from each other and from
    the two round 3 partitions."""
    seen = {key(b) for b in r3.partitions(r3.DEFAULT_SEED).values()}
    rng = random.Random(seed)
    out: dict[int, list[list[str]]] = {}
    for rev in REVIEWS:
        while True:
            ids = IDS[:]
            rng.shuffle(ids)
            batches = [ids[i:i + BATCH_SIZE] for i in range(0, len(ids), BATCH_SIZE)]
            if key(batches) not in seen:
                seen.add(key(batches))
                out[rev] = batches
                break
    return out


def build(out: pathlib.Path, seed: int = DEFAULT_SEED) -> dict:
    out = out.resolve()
    for sub in ("prompts", "raw", "files", "helper_prompts"):
        (out / sub).mkdir(parents=True, exist_ok=True)
    for sid in IDS:
        (out / r3.snippet_rel(sid)).write_text(
            (ROOT / "corpus" / "snippets" / f"{sid}.py").read_text())
    prompts, calls = [], []
    for rev, batches in partitions(seed).items():
        for b, batch in enumerate(batches, 1):
            call_id = f"r{rev}-b{b}"
            rel = f"prompts/{call_id}.txt"
            (out / rel).write_text(r3.build_prompt(batch, out))
            prompts.append({"call_id": call_id, "review": rev, "batch": b,
                            "prompt_path": rel, "snippet_ids": batch,
                            "snippet_paths": [r3.snippet_rel(x) for x in batch]})
    for tier, model in TIERS.items():
        for p in prompts:
            ans = f"raw/{tier}__{p['call_id']}.txt"
            hp = f"helper_prompts/{tier}__{p['call_id']}.txt"
            (out / hp).write_text(HELPER.format(prompt=out / p["prompt_path"],
                                                answer=out / ans))
            calls.append({
                "call_id": p["call_id"], "tier": tier, "requested_model": model,
                "agent_model": AGENT_MODEL[tier],
                "review": p["review"], "rater": f"{tier}{p['review']}",
                "prompt_path": p["prompt_path"], "helper_prompt_path": hp,
                "answer_path": ans, "snippet_ids": p["snippet_ids"],
            })
    manifest = {
        "round": 4, "seed": seed, "batch_size": BATCH_SIZE, "reviews": list(REVIEWS),
        "tiers": TIERS, "paths_are_relative_to": "the run directory given to --out",
        "prompts": prompts, "calls": calls,
    }
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    return manifest


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", required=True, type=pathlib.Path)
    ap.add_argument("--seed", type=int, default=DEFAULT_SEED)
    a = ap.parse_args(argv)
    m = build(a.out, a.seed)
    print(f"wrote {len(m['prompts'])} prompts and {len(m['calls'])} calls to {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
