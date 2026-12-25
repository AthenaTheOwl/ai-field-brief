"""W52 paper lane: list arXiv submissions whose first version is dated 2026-12-19..2026-12-25 in cs.SE, cs.AI, cs.CL and
cs.CR and whose title or abstract mentions agents, harnesses, evaluation or tool use. Dates come from the arXiv API
`published` field (v1). Output: ops/w52/arxiv.tsv. Leads only; a pick is re-read from its own page."""
import re, time, urllib.request, urllib.parse, html
from pathlib import Path
OUT = Path(__file__).with_name("arxiv.tsv")
KW = re.compile(r"(?i)\b(agent|agents|agentic|harness|LLM judge|judge|benchmark|evaluat|tool call|tool use|MCP|prompt injection|coding|sandbox|context window|memory)\b")
rows, seen = [], set()
for cat in ("cs.SE", "cs.AI", "cs.CL", "cs.CR"):
    for start in range(0, 2000, 200):
        q = f"cat:{cat} AND submittedDate:[202612190000 TO 202612252359]"
        url = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode(
            {"search_query": q, "start": start, "max_results": 200, "sortBy": "submittedDate", "sortOrder": "descending"})
        raw = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; research-reader)"}), timeout=60).read().decode("utf-8", "replace")
        entries = re.findall(r"(?s)<entry>(.*?)</entry>", raw)
        for e in entries:
            aid = re.search(r"<id>http://arxiv.org/abs/([^<v]+)v(\d+)</id>", e)
            pub = re.search(r"<published>([^<]+)</published>", e).group(1)[:10]
            title = re.sub(r"\s+", " ", html.unescape(re.search(r"(?s)<title>(.*?)</title>", e).group(1))).strip()
            summ = re.sub(r"\s+", " ", html.unescape(re.search(r"(?s)<summary>(.*?)</summary>", e).group(1))).strip()
            if not aid or aid.group(1) in seen or not ("2026-12-19" <= pub <= "2026-12-25"):
                continue
            seen.add(aid.group(1))
            if KW.search(title) or len(KW.findall(summ)) >= 3:
                rows.append((pub, cat, aid.group(1), title[:160], summ[:400]))
        if len(entries) < 200:
            break
        time.sleep(3)
rows.sort(reverse=True)
OUT.write_text("published\tcat\tid\ttitle\tabstract\n" + "\n".join("\t".join(r) for r in rows) + "\n", encoding="utf-8")
print("in-window listed:", len(seen), "keyword matches:", len(rows))
