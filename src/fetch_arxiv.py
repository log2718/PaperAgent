"""Fetch titles and abstracts of arXiv machine-learning papers to use as distractors in the corpus-size test
(src/distractor_scaling.py). Metadata only, through the public arXiv API at its polite rate of one request per 3 seconds.

    python src/fetch_arxiv.py                      # data/distractors/arxiv_abstracts.jsonl
"""
import json
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

from ingest import ROOT

OUT = ROOT / "data" / "distractors" / "arxiv_abstracts.jsonl"
CATEGORIES = ("cs.LG", "cs.CV", "cs.CL")
YEARS = range(2017, 2026)
PER_QUERY = 400                                   # per category and year, so the set spans nine years and three fields
NS = {"a": "http://www.w3.org/2005/Atom"}
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())


def fetch(cat, year):
    query = f"cat:{cat} AND submittedDate:[{year}01010000 TO {year}12312359]"
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": query, "start": 0, "max_results": PER_QUERY, "sortBy": "submittedDate", "sortOrder": "descending"})
    req = urllib.request.Request(url, headers={"User-Agent": "paperagent-distractor-test/1.0"})
    for wait in (30, 60, 120, 240, 480):               # the API answers 429 or 503 when it is busy: back off and retry
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                root = ET.fromstring(r.read())
            break
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504):
                raise
            print(f"HTTP {e.code} from the arXiv API, waiting {wait} s", flush=True)
            time.sleep(wait)
    else:
        raise SystemExit("the arXiv API kept failing; try again later")
    for e in root.findall("a:entry", NS):
        yield {"arxiv_id": e.findtext("a:id", "", NS).rsplit("/abs/", 1)[-1], "title": " ".join(e.findtext("a:title", "", NS).split()),
               "abstract": " ".join(e.findtext("a:summary", "", NS).split()), "published": e.findtext("a:published", "", NS)[:10],
               "category": cat}


def main():
    ours = {norm(json.loads(l)["title"]) for l in open(ROOT / "data" / "paper" / "chunks.jsonl", encoding="utf-8")}
    seen, rows = set(), []
    for cat in CATEGORIES:
        for year in YEARS:
            got = list(fetch(cat, year))
            new = [g for g in got if g["arxiv_id"] not in seen and norm(g["title"]) not in ours and g["abstract"]]
            seen |= {g["arxiv_id"] for g in new}
            rows += new
            print(f"{cat} {year}: {len(got)} fetched, {len(new)} new, {len(rows)} total", flush=True)
            time.sleep(3)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
    print(f"{len(rows)} distractor abstracts -> {OUT}")


if __name__ == "__main__":
    main()
