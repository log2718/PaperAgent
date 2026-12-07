"""Corpus-size test for paper selection, with no answer-model calls.

The 15 papers are mixed with M distractor arXiv papers (src/fetch_arxiv.py: title and abstract only) and the 28 text-involving
development questions are run through paper-level retrieval: dense search over title + abstract, BM25 over the same text, and the
two merged with reciprocal rank fusion. A distractor never counts as a hit, so the metrics show how often the needed papers are
still in the top N as the corpus grows. This tests paper selection only. Chunk search over distractor full text is not tested.

    python src/distractor_scaling.py                   # nomic
    EMBEDDER=bge-m3 python src/distractor_scaling.py   # writes runs/distractor_scaling_bge-m3.md
"""
import json
import random
import re
import statistics

import numpy as np
from sklearn.feature_extraction.text import CountVectorizer

from evaluate import gold_pages, load_sheet
from ingest import ABSTRACT_WORDS, ROOT
from retrieve import EMBEDDER, EMBEDDERS, _embed, _query_vector, _suffix, load_chunks
from retrieval_metrics import score

SIZES, SEEDS = (0, 100, 1000, None), 5            # None = every distractor fetched; one sample, so no seed spread
TOP_N = (3, 10)
RRF_K = 60
DISTRACTORS = ROOT / "data" / "distractors" / "arxiv_abstracts.jsonl"


def distractor_vectors(texts):
    cache = ROOT / "data" / "distractors" / f"emb_{EMBEDDER}.npy"
    if cache.exists() and np.load(cache, mmap_mode="r").shape[0] == len(texts):
        return np.load(cache)
    vectors = _embed(texts, "doc")
    np.save(cache, vectors)
    return vectors


class BM25:
    """BM25 over a fixed pool; idf and average length are recomputed for each sample of the pool."""

    def __init__(self, texts, k1=1.5, b=0.75):
        self.k1, self.b = k1, b
        self.vec = CountVectorizer(lowercase=True, token_pattern=r"(?u)\b\w\w+\b", stop_words="english")
        self.tf = self.vec.fit_transform(texts).tocsr()
        self.length = np.asarray(self.tf.sum(axis=1)).ravel()

    def scores(self, query, rows):
        tf = self.tf[rows]
        n, length = tf.shape[0], self.length[rows]
        df = np.asarray((tf > 0).sum(axis=0)).ravel()
        idf = np.log(1 + (n - df + 0.5) / (df + 0.5))
        q = self.vec.transform([query]).toarray().ravel() > 0
        sub = tf[:, np.where(q)[0]].tocoo()
        denom = sub.data + self.k1 * (1 - self.b + self.b * length[sub.row] / length.mean())
        weight = idf[np.where(q)[0]][sub.col] * sub.data * (self.k1 + 1) / denom
        out = np.zeros(n)
        np.add.at(out, sub.row, weight)
        return out


def ranking(values):
    """Indices of `values` from best to worst (ties broken by index)."""
    return np.argsort(-values, kind="stable")


class Pool:
    """The 15 papers plus every fetched distractor, with the embeddings and BM25 statistics needed to rank any sample of it."""

    def __init__(self):
        self.gold = gold_pages()
        self.units = units = load_chunks("paper")                  # the 15 papers, one unit each
        self.names = [u["paper"] for u in units]
        self.last_page = {u["paper"]: u["page_end"] for u in units}
        self.qs = [q for q in load_sheet("Questions") if q["split"] == "development" and q["data_source_type"] != "table-only"]
        self.req = {q["question_id"]: {x.strip() for x in q["required_papers"].split(";")} for q in self.qs}
        self.qtype = {q["question_id"]: q["question_type"] for q in self.qs}
        self.dis = [json.loads(l) for l in open(DISTRACTORS, encoding="utf-8")]
        self.text = [u["embed_text"] for u in units] + [f"{d['title']}\n{' '.join(d['abstract'].split()[:ABSTRACT_WORDS])}" for d in self.dis]
        self.vec = np.vstack([_embed([u["embed_text"] for u in units], "doc"), distractor_vectors(self.text[len(units):])])
        self.bm25 = BM25(self.text)
        self.qvec = {q["question_id"]: _query_vector(q["question"])[0] for q in self.qs}

    def sample(self, size, seed):
        """Row indices of the 15 papers plus `size` distractors (None = all) drawn with `seed`."""
        n = len(self.units)
        picked = [] if size == 0 else range(len(self.dis)) if size is None else random.Random(seed).sample(range(len(self.dis)), size)
        return list(range(n)) + [n + i for i in picked]

    def rankings(self, q, rows):
        """Row positions (into `rows`) from best to worst for dense, BM25 and their reciprocal-rank fusion."""
        d_rank = ranking(self.vec[rows] @ self.qvec[q["question_id"]])
        k_rank = ranking(self.bm25.scores(q["question"], rows))
        fused = np.zeros(len(rows))
        for rank in (d_rank, k_rank):
            fused[rank] += 1 / (RRF_K + 1 + np.arange(len(rows)))
        return {"dense": d_rank, "bm25": k_rank, "hybrid": ranking(fused)}

    def hits(self, rows, positions):
        """Hit dicts for `score()`: a corpus paper covers all its pages, a distractor never counts."""
        n = len(self.units)
        return [{"paper": self.names[rows[r]], "page_start": 1, "page_end": self.last_page[self.names[rows[r]]], "chunk_id": str(rows[r])}
                if rows[r] < n else {"paper": "(distractor)", "page_start": 0, "page_end": 0, "chunk_id": str(rows[r])} for r in positions]


def main():
    pool = Pool()
    units, qs, req, qtype, dis, gold = pool.units, pool.qs, pool.req, pool.qtype, pool.dis, pool.gold
    print(f"{len(units)} papers + {len(dis)} distractors, {len(qs)} questions, embedder {EMBEDDER}", flush=True)

    results = {}                                                   # (method, M) -> list over samples of {question_id: {...}}
    for size in SIZES:
        m = len(dis) if size is None else min(size, len(dis))
        for seed in range(1 if size in (0, None) else SEEDS):
            rows = pool.sample(size, seed)
            per = {"dense": {}, "bm25": {}, "hybrid": {}}
            for q in qs:
                i = q["question_id"]
                for method, order in pool.rankings(q, rows).items():
                    per[method][i] = {n: score(pool.hits(rows, order[:n]), gold[i], req[i], 0) for n in TOP_N}
            for method in per:
                results.setdefault((method, m), []).append(per[method])
            print(f"M={m} seed={seed} done", flush=True)

    mean = statistics.mean
    head = f" with {EMBEDDER} ({EMBEDDERS[EMBEDDER]['model']})" if _suffix else ""
    lines = [f"# Distractor scaling{head}", "",
             f"{len(units)} papers plus M distractor arXiv papers (title and abstract only, cs.LG, cs.CV and cs.CL, 2017-2025, {len(dis)} fetched). "
             f"{len(qs)} text-involving development questions, no answer-model calls. Paper-level retrieval over title and the first {ABSTRACT_WORDS} abstract words. "
             "A distractor never counts as a hit. Sizes 100 and 1,000 are means over 5 random samples (range in brackets); 0 and the full set are single samples. "
             "'Papers retrieved' is the share of a question's required papers in the top N, 'all needed' the share of questions with every required paper in the top N, "
             "and 'gold pages' the share of the workbook's evidence pages inside the retrieved papers (a whole paper covers all its pages).", "",
             "| Method | Distractors | Papers retrieved, N=3 | All needed, N=3 | Gold pages, N=3 | Papers retrieved, N=10 | All needed, N=10 |", "|---|---|---|---|---|---|---|"]
    summary = {}
    for (method, m), samples in results.items():
        def agg(metric, n):
            per_sample = [mean([x[n][metric] for x in s.values()]) for s in samples]
            return per_sample
        allneeded = lambda n: [mean([x[n]["papers"] == 1 for x in s.values()]) for s in samples]
        cells = []
        for vals in (agg("papers", 3), allneeded(3), agg("pages", 3), agg("papers", 10), allneeded(10)):
            spread = f" [{min(vals):.2f}-{max(vals):.2f}]" if len(vals) > 1 else ""
            cells.append(f"{mean(vals):.2f}{spread}")
        summary[f"{method} M={m}"] = cells
    for method in ("dense", "bm25", "hybrid"):
        for (meth, m), _ in results.items():
            if meth == method:
                lines.append(f"| {method} | {m:,} | " + " | ".join(summary[f"{method} M={m}"]) + " |")
    biggest = max(m for _, m in results)
    types = sorted(set(qtype.values()))
    lines += ["", f"Papers retrieved at N=3 by question type, with 0 and {biggest:,} distractors:", "",
              "| Method | Distractors | " + " | ".join(f"{t} (n={sum(v == t for v in qtype.values())})" for t in types) + " |", "|---|---|" + "---|" * len(types)]
    for method in ("dense", "bm25", "hybrid"):
        for m in (0, biggest):
            s = results[(method, m)][0]
            lines.append(f"| {method} | {m:,} | " + " | ".join(f"{mean([x[3]['papers'] for i, x in s.items() if qtype[i] == t]):.2f}" for t in types) + " |")
    out = ROOT / "runs" / f"distractor_scaling{_suffix}"
    out.with_suffix(".md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    out.with_suffix(".json").write_text(json.dumps(summary, indent=1))
    print("\n".join(lines))
    print(f"-> {out.with_suffix('.md')}")


if __name__ == "__main__":
    main()
