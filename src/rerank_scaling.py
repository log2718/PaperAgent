"""LLM rerank of the hybrid shortlist in the corpus-size test (no held-out questions).

For each of the 28 text-involving development questions, hybrid search (dense + BM25, src/distractor_scaling.py) ranks the 15 papers
plus M distractor abstracts and keeps the top SHORTLIST (default 50). The answer model reads those titles and abstracts, numbered without paper
short names so a corpus paper has no label advantage, and picks 3. Metrics match the hybrid rows of distractor_scaling.md.

    python src/rerank_scaling.py                   # nomic
    EMBEDDER=bge-m3 python src/rerank_scaling.py   # writes runs/rerank_scaling_bge-m3.md
"""
import concurrent.futures
import json
import os
import re
import statistics

import answer
from distractor_scaling import Pool, TOP_N
from ingest import ROOT
from retrieve import EMBEDDER, _suffix
from retrieval_metrics import score

SHORTLIST = int(os.environ.get("SHORTLIST", 50))                 # SHORTLIST=100 python src/rerank_scaling.py
SIZES = (None,) if os.environ.get("FULL_ONLY") else (1000, None)  # FULL_ONLY=1 skips the 1,000-distractor setting
PICK, SEED = 3, 0
_tag = f"{_suffix}_top{SHORTLIST}" if SHORTLIST != 50 else _suffix
SYSTEM = ("You select papers for a question-answering system. You are given numbered papers (title and abstract) and a question. "
          f"Pick the {PICK} papers most likely to contain what is needed to answer the question. If the question names or describes "
          "specific papers, include each of them. Reply with only a JSON list of the paper numbers, best first, for example [4, 17, 2].")


def pick(question, shortlist, text):
    listing = "\n\n".join(f"[{n}] {text[row]}" for n, row in enumerate(shortlist, 1))
    prompt = f"Papers:\n\n{listing}\n\nQuestion: {question}"
    for _ in range(2):
        reply = answer.llm(prompt, SYSTEM)
        m = re.search(r"\[[\d,\s]*\]", reply)
        try:
            nums = json.loads(m.group(0)) if m else []
        except json.JSONDecodeError:
            nums = []
        nums = [n for n in dict.fromkeys(nums) if isinstance(n, int) and 1 <= n <= len(shortlist)][:PICK]
        if nums:
            return [n - 1 for n in nums], reply
        prompt += "\n\nYour reply did not contain a JSON list of paper numbers. Reply with only that list."
    raise ValueError(f"no usable reply: {reply[:200]}")


def main():
    pool = Pool()
    cache_path = ROOT / "runs" / f"rerank_scaling{_tag}.cache.jsonl"
    cache = {}
    if cache_path.exists():
        for line in open(cache_path, encoding="utf-8"):
            r = json.loads(line)
            cache[(r["size"], r["question_id"])] = r
    results, cost = {}, {}
    for size in SIZES:
        m = len(pool.dis) if size is None else size
        rows = pool.sample(size, SEED)
        jobs = {}
        for q in pool.qs:
            order = pool.rankings(q, rows)["hybrid"]
            jobs[q["question_id"]] = (q, order, [rows[r] for r in order[:SHORTLIST]])
        todo = [i for i in jobs if (m, i) not in cache]
        before = dict(answer._usage)

        def run(i):
            q, order, shortlist = jobs[i]
            chosen, reply = pick(q["question"], shortlist, pool.text)
            return {"size": m, "question_id": i, "chosen_rows": [shortlist[c] for c in chosen], "reply": reply}

        with concurrent.futures.ThreadPoolExecutor(4) as ex, open(cache_path, "a", encoding="utf-8") as f:
            for r in ex.map(run, todo):
                cache[(m, r["question_id"])] = r
                f.write(json.dumps(r) + "\n")
                f.flush()
        cost[m] = {k: answer._usage[k] - before.get(k, 0) for k in ("calls", "cost_usd")}
        rec = {"hybrid top 3": {}, f"hybrid top {SHORTLIST}": {}, "reranked 3": {}}
        for i, (q, order, shortlist) in jobs.items():
            hit = lambda rs: [h for r in rs for h in pool.hits(rows, [rows.index(r)])]
            rec["hybrid top 3"][i] = score(pool.hits(rows, order[:3]), pool.gold[i], pool.req[i], 0)
            rec[f"hybrid top {SHORTLIST}"][i] = score(pool.hits(rows, order[:SHORTLIST]), pool.gold[i], pool.req[i], 0)
            rec["reranked 3"][i] = score(hit(cache[(m, i)]["chosen_rows"]), pool.gold[i], pool.req[i], 0)
        results[m] = rec
    mean = statistics.mean
    head = f" with {EMBEDDER}" if _suffix else ""
    lines = [f"# LLM rerank of the hybrid shortlist (top {SHORTLIST}){head}", "",
             f"Hybrid search keeps the top {SHORTLIST} of the 15 papers plus M distractor abstracts, and {answer.LLM_MODEL} picks {PICK} from their titles and abstracts "
             f"(numbered, no paper short names). {len(pool.qs)} text-involving development questions, one random sample of distractors (seed {SEED}). "
             "'Papers retrieved' is the share of a question's required papers selected, 'all needed' the share of questions with every required paper selected, "
             "and 'gold pages' the share of the workbook's evidence pages inside the selected papers.", "",
             "| Distractors | Selection | Papers retrieved | All needed | Gold pages |", "|---|---|---|---|---|"]
    for m, rec in results.items():
        for name, per in rec.items():
            lines.append(f"| {m:,} | {name} | {mean([x['papers'] for x in per.values()]):.2f} | "
                         f"{mean([x['papers'] == 1 for x in per.values()]):.2f} | {mean([x['pages'] for x in per.values()]):.2f} |")
    types = sorted(set(pool.qtype.values()))
    biggest = max(results)
    lines += ["", f"Papers retrieved by question type at {biggest:,} distractors:", "",
              "| Selection | " + " | ".join(f"{t} (n={sum(v == t for v in pool.qtype.values())})" for t in types) + " |", "|---|" + "---|" * len(types)]
    for name, per in results[biggest].items():
        lines.append(f"| {name} | " + " | ".join(f"{mean([x['papers'] for i, x in per.items() if pool.qtype[i] == t]):.2f}" for t in types) + " |")
    lines += ["", "Cost of the rerank calls (list price, new calls only):", "", "| Distractors | Calls | Cost |", "|---|---|---|"]
    for m, c in cost.items():
        lines.append(f"| {m:,} | {c['calls']:.0f} | ${c['cost_usd']:.2f} |" if c["calls"] else f"| {m:,} | cached | |")
    path = ROOT / "runs" / f"rerank_scaling{_tag}.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"-> {path}")


if __name__ == "__main__":
    main()
