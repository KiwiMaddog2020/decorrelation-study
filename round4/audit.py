#!/usr/bin/env python3
"""Audit round 4 helper transcripts: served model and tool use per call.

Usage: python3 round4/audit.py --run RUN_DIR --transcripts DIR [--out round4/audit.json]

DIR holds the helper transcripts (agent-*.jsonl). Each transcript is matched to
its call by the answer path named in its first user message. For every
transcript the script records the model id on each assistant message, the
requested model, and every tool call with its target, then applies the rules in
round4/PRE_REGISTRATION_R4.md (Audit). When a call has several transcripts
(a rerun), the latest is the one that counts and the earlier ones are listed.
Writes JSON; refuses to overwrite a differing file. Stdlib only.
"""
from __future__ import annotations
import argparse, json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
# Harness mechanism every helper is told to use to end its turn (see
# PRE_REGISTRATION_R4.md, Amendment 1). Its input is checked separately.
HANDBACK = {"SubagentHandback", "mcp__claude-code-remote__SubagentHandback"}


def read_jsonl(path):
    out = []
    for line in path.read_text().splitlines():
        try:
            out.append(json.loads(line))
        except json.JSONDecodeError:
            out.append({"type": "_unparsable"})
    return out


def first_user_text(events):
    for e in events:
        if e.get("type") == "user":
            c = e.get("message", {}).get("content")
            if isinstance(c, str):
                return c
            if isinstance(c, list):
                return "\n".join(b.get("text", "") for b in c if isinstance(b, dict))
    return ""


def summarize(events):
    models, requested, tools, start = {}, set(), [], None
    for e in events:
        if start is None and e.get("timestamp"):
            start = e["timestamp"]
        if e.get("type") != "assistant":
            continue
        msg = e.get("message", {})
        m = msg.get("model")
        if m and m != "<synthetic>":
            models[m] = models.get(m, 0) + 1
        if e.get("requestedModel"):
            requested.add(e["requestedModel"])
        for b in msg.get("content") or []:
            if isinstance(b, dict) and b.get("type") == "tool_use":
                inp = b.get("input") or {}
                target = inp.get("file_path") or inp.get("path") or inp.get("command") or ""
                row = {"name": b.get("name"), "target": target, "input_keys": sorted(inp)}
                if b.get("name") in HANDBACK:
                    row["message_len"] = len(str(inp.get("message", "")))
                tools.append(row)
    return models, sorted(requested), tools, start


def check(call, run, models, tools):
    allowed_reads = {str(run / call["prompt_path"])} | {
        str(run / f"files/snippet-{s}.txt") for s in call["snippet_ids"]}
    answer = str(run / call["answer_path"])
    problems, writes = [], 0
    for t in tools:
        if t["name"] == "Read" and t["target"] in allowed_reads:
            continue
        if t["name"] == "Write" and t["target"] == answer:
            writes += 1
            continue
        if t["name"] in HANDBACK:
            if t.get("message_len", 0) > 200:
                problems.append(f"hand-back message too long ({t['message_len']} chars)")
            continue
        problems.append(f"disallowed tool: {t['name']} {t['target']}".rstrip())
    if writes != 1:
        problems.append(f"answer written {writes} times (expected 1)")
    bad = {m: n for m, n in models.items() if m != call["requested_model"]}
    if bad:
        problems.append(f"served by other model(s): {bad}")
    if not models:
        problems.append("no assistant message with a model id")
    return problems


def audit(run: pathlib.Path, tdir: pathlib.Path):
    manifest = json.loads((run / "manifest.json").read_text())
    by_answer = {str(run / c["answer_path"]): c for c in manifest["calls"]}
    found: dict[str, list] = {}
    for p in sorted(tdir.glob("agent-*.jsonl")):
        ev = read_jsonl(p)
        text = first_user_text(ev)
        hits = [a for a in by_answer if a in text]
        if len(hits) != 1:
            continue
        models, requested, tools, start = summarize(ev)
        found.setdefault(hits[0], []).append({
            "transcript": p.name, "started": start, "models": models,
            "requested_models": requested, "tools": tools})
    rows = []
    for answer, call in by_answer.items():
        tr = sorted(found.get(answer, []), key=lambda x: x["started"] or "")
        row = {"call": f"{call['tier']}__{call['call_id']}", "tier": call["tier"],
               "rater": call["rater"], "requested_model": call["requested_model"],
               "attempts": len(tr)}
        if not tr:
            row.update({"problems": ["no transcript found"], "counted": None})
        else:
            last = tr[-1]
            row.update({"counted": last, "problems": check(call, run, last["models"], last["tools"]),
                        "earlier_attempts": [
                            dict(t, problems=check(call, run, t["models"], t["tools"]))
                            for t in tr[:-1]]})
        rows.append(row)
    calls_per_tier = {}
    for r in rows:
        calls_per_tier[r["tier"]] = calls_per_tier.get(r["tier"], 0) + r["attempts"]
    return {"run_manifest_seed": manifest["seed"], "calls": rows,
            "transcripts_per_tier": calls_per_tier,
            "total_transcripts": sum(calls_per_tier.values()),
            "calls_with_problems": [r["call"] for r in rows if r["problems"]]}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--run", required=True, type=pathlib.Path)
    ap.add_argument("--transcripts", required=True, type=pathlib.Path)
    ap.add_argument("--out", type=pathlib.Path, default=HERE / "audit.json")
    ap.add_argument("--print-only", action="store_true")
    a = ap.parse_args(argv)
    res = audit(a.run.resolve(), a.transcripts)
    text = json.dumps(res, indent=1) + "\n"
    print(f"transcripts {res['total_transcripts']} {res['transcripts_per_tier']}; "
          f"calls with problems: {len(res['calls_with_problems'])}")
    for r in res["calls"]:
        if r["problems"]:
            print(f"  {r['call']}: {'; '.join(r['problems'])}")
    if a.print_only:
        return 0
    if a.out.exists() and a.out.read_text() != text:
        print(f"refusing to overwrite {a.out} (content differs)")
        return 2
    a.out.write_text(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
