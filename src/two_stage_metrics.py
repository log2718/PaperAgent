"""Retrieval-only check of a two-stage design: pick N papers from the title + abstract index, then take the top K token chunks
inside those papers only. No answer-model calls. Compares gold-page coverage and context size with flat top-K over all chunks.

    python src/two_stage_metrics.py                 # nomic (baseline embedder)
    EMBEDDER=bge-m3 python src/two_stage_metrics.py  # writes runs/two_stage_metrics_bge-m3.md
"""
import collections
import statistics

from transformers import AutoTokenizer

from evaluate import gold_pages, load_sheet
from ingest import EMBED_MODEL, ROOT, n_tokens
from retrieve import EMBEDDER, _suffix, load_chunks, search_papers
from retrieval_metrics import score

PAPERS_N, CHUNKS_K = (1, 2, 3, 5), (3, 5, 10, 20)


def main():
    tok = AutoTokenizer.from_pretrained(EMBED_MODEL, trust_remote_code=True)
    tok.model_max_length = 10**9
    total = len(load_chunks("token"))
    qs = [q for q in load_sheet("Questions") if q["split"] == "development" and q["data_source_type"] != "table-only"]
    gold = gold_pages()
    req = {q["question_id"]: {x.strip() for x in q["required_papers"].split(";")} for q in qs}
    res = collections.defaultdict(dict)                          # (stage-1 papers, K) -> question_id -> metrics
    for q in qs:
        i, text = q["question_id"], q["question"]
        ranked_papers = [h["paper"] for h in search_papers(text, 15, "paper")]
        ranked_chunks = search_papers(text, total)               # every chunk, best first
        sizes = {h["chunk_id"]: h["tokens"] or n_tokens(tok, h["text"]) for h in ranked_chunks}
        for n in (None,) + PAPERS_N:                             # None = flat search over all papers
            keep = ranked_chunks if n is None else [h for h in ranked_chunks if h["paper"] in ranked_papers[:n]]
            for k in CHUNKS_K:
                hits = keep[:k]
                res[(n, k)][i] = score(hits, gold[i], req[i], sum(sizes[h["chunk_id"]] for h in hits))
    mean = lambda xs: statistics.mean(xs)
    head = f" with {EMBEDDER}" if _suffix else ""
    lines = [f"# Two-stage retrieval check{head}", "",
             f"{len(qs)} text-involving development questions; no answer-model calls. Stage 1 picks N papers from the title + abstract index, "
             "stage 2 takes the top K token chunks inside those papers. 'flat' is the baseline: top K over all chunks of all papers.", "",
             "| Stage 1 | K chunks | Gold pages covered | Papers retrieved | MRR | Mean context tokens |", "|---|---|---|---|---|---|"]
    for (n, k), per in res.items():
        m = list(per.values())
        lines.append(f"| {'flat' if n is None else f'{n} paper' + ('s' if n > 1 else '')} | {k} | {mean([x['pages'] for x in m]):.2f} | "
                     f"{mean([x['papers'] for x in m]):.2f} | {mean([x['mrr'] for x in m]):.2f} | {mean([x['tokens'] for x in m]):,.0f} |")
    path = ROOT / "runs" / f"two_stage_metrics{_suffix}.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"-> {path}")


if __name__ == "__main__":
    main()
