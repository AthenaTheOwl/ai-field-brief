"""W50: fetch the shortlisted primaries in full to .tmp/w50/prim/<key>.txt (stripped text) and .raw (HTML), and GitHub
release bodies via the API to .tmp/w50/prim/<key>.txt. Prints the page's own date fields for re-dating."""
import html, json, re, subprocess, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).parents[2]
OUT = ROOT / ".tmp/w50/prim"
OUT.mkdir(parents=True, exist_ok=True)
PAGES = {'gh-fusion': 'https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/',
    'foundry-aks': 'https://devblogs.microsoft.com/foundry/hosted-agents-on-your-own-aks-public-preview/',
    'joint-crypto-anthropic': 'https://www.anthropic.com/news/joint-statement-cryptography',
    'joint-crypto-openai': 'https://openai.com/index/joint-statement-recent-advances-cryptography/',
    'claude-wag': 'https://claude.com/resources/articles/workload-authorization-grant',
    'claude-ideas-agents': 'https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents',
    'claude-tag-slack': 'https://claude.com/resources/articles/claude-tag-generally-available-in-slack',
    'openai-vuln': 'https://openai.com/index/vulnerability-response-with-ai/',
    'hf-harness-adapters': 'https://huggingface.co/blog/harness-adapters-for-all',
    'hf-pq-ssh': 'https://huggingface.co/blog/ssh-post-quantum',
    'llama-doc-bench': 'https://www.llamaindex.ai/blog/evaluation-how-good-is-a-parse',
    'meta-ads-fleet': 'https://engineering.fb.com/2026/12/07/ml-applications/from-domain-expertise-to-ai-agents-scaling-ads-inference-fleet-optimization-',
    'vercel-rate-limits': 'https://vercel.com/changelog/workflow-sdk-adds-durable-rate-limits',
    'vercel-sandbox-desktop': 'https://vercel.com/changelog/stream-a-vercel-sandbox-desktop-to-your-browser-or-chat-client',
    'cursor-multiplayer': 'https://cursor.com/changelog/multiplayer-slack',
    'edge-pq': 'https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/',
    'freehand': 'https://microsoft.github.io/FreeHand/',
    'arxiv-tokens-go': 'https://arxiv.org/html/2612.11850v1',
    'abs-tokens-go': 'https://arxiv.org/abs/2612.11850',
    'arxiv-rules-visible': 'https://arxiv.org/html/2612.09551v1',
    'abs-rules-visible': 'https://arxiv.org/abs/2612.09551',
    'arxiv-process-req': 'https://arxiv.org/html/2612.12229v1',
    'abs-process-req': 'https://arxiv.org/abs/2612.12229',
    'arxiv-harness-safety': 'https://arxiv.org/html/2612.09954v1',
    'abs-harness-safety': 'https://arxiv.org/abs/2612.09954',
    'arxiv-memory-leak': 'https://arxiv.org/html/2612.12108v1',
    'abs-memory-leak': 'https://arxiv.org/abs/2612.12108',
    'arxiv-livelock': 'https://arxiv.org/html/2612.09306v1',
    'abs-livelock': 'https://arxiv.org/abs/2612.09306',
    'arxiv-skill-ablation': 'https://arxiv.org/html/2612.12725v1',
    'abs-skill-ablation': 'https://arxiv.org/abs/2612.12725',
    'arxiv-retry-quit': 'https://arxiv.org/html/2612.08648v1',
    'abs-retry-quit': 'https://arxiv.org/abs/2612.08648',
    'arxiv-subtraction': 'https://arxiv.org/html/2612.08852v1',
    'abs-subtraction': 'https://arxiv.org/abs/2612.08852',
    'arxiv-judge-gating': 'https://arxiv.org/html/2612.08485v1',
    'abs-judge-gating': 'https://arxiv.org/abs/2612.08485'}
RELEASES = {'cc-2.1.340': ('anthropics/claude-code', 'v2.1.340'),
    'cc-2.1.339': ('anthropics/claude-code', 'v2.1.339'),
    'mcp-ts-server-2.5.0': ('modelcontextprotocol/typescript-sdk', '@modelcontextprotocol/server@2.5.0'),
    'mcp-ts-client-2.5.0': ('modelcontextprotocol/typescript-sdk', '@modelcontextprotocol/client@2.5.0'),
    'mcp-ts-core-2.5.0': ('modelcontextprotocol/typescript-sdk', '@modelcontextprotocol/core@2.5.0'),
    'lc-1.5.3': ('langchain-ai/langchain', 'langchain==1.5.3'),
    'lc-openai-1.8.8': ('langchain-ai/langchain', 'langchain-openai==1.8.8'),
    'lc-core-1.9.2': ('langchain-ai/langchain', 'langchain-core==1.9.2'),
    'lg-1.3.0': ('langchain-ai/langgraph', '1.3.0'),
    'lg-cli-0.5.0': ('langchain-ai/langgraph', 'cli==0.5.0'),
    'da-code-0.2.19': ('langchain-ai/deepagents', 'deepagents-code==0.2.19'),
    'da-code-0.2.18': ('langchain-ai/deepagents', 'deepagents-code==0.2.18'),
    'da-code-0.2.17': ('langchain-ai/deepagents', 'deepagents-code==0.2.17'),
    'da-0.7.46': ('langchain-ai/deepagents', 'deepagents==0.7.46'),
    'da-0.7.45': ('langchain-ai/deepagents', 'deepagents==0.7.45'),
    'oai-agents-a6': ('openai/openai-agents-python', 'v1.0.0-alpha.6'),
    'oai-agents-a5': ('openai/openai-agents-python', 'v1.0.0-alpha.5'),
    'codex-0.175.0': ('openai/codex', 'rust-v0.175.0'),
    'crewai-1.15.51': ('crewAIInc/crewAI', '1.15.51'),
    'vercel-ai-7.1.3': ('vercel/ai', 'ai@7.1.3'),
    'maf-py-1.27.0': ('microsoft/agent-framework', 'python-1.27.0'),
    'maf-dotnet-1.29.0': ('microsoft/agent-framework', 'dotnet-1.29.0'),
    'pai-2.80.0': ('pydantic/pydantic-ai', 'v2.80.0'),
    'pai-1.107.12': ('pydantic/pydantic-ai', 'v1.107.12'),
    'litellm-1.113.0': ('BerriAI/litellm', 'v1.113.0'),
    'anthropic-py-2.18.0': ('anthropics/anthropic-sdk-python', 'v2.18.0'),
    'gemini-cli-0.73.0': ('google-gemini/gemini-cli', 'v0.73.0'),
    'browser-use-1.0.12': ('browser-use/browser-use', '1.0.12'),
    'langfuse-4.95.0': ('langfuse/langfuse', 'v4.95.0'),
    'cfa-0.35.1': ('cloudflare/agents', 'agents@0.35.1'),
    'cf-think-0.25.1': ('cloudflare/agents', '@cloudflare/think@0.25.1')}


def page(item):
    key, url = item
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) ai-field-brief"})
        raw = urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "replace")
        (OUT / f"{key}.raw").write_text(raw, encoding="utf-8")
        art = re.sub(r"(?is)<(script|style|svg)\b[^>]*>.*?</\1>", " ", raw)
        txt = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", art)))
        (OUT / f"{key}.txt").write_text(txt, encoding="utf-8")
        dates = sorted(set(re.findall(r'(?:datePublished|dateModified|published_time|modified_time)"?\s*(?::|content=)\s*"([^"]{10,25})', raw)))[:4]
        return f"{key:20s} ok   {len(txt):7d} {dates}"
    except Exception as e:  # noqa: BLE001
        return f"{key:20s} FAIL {e}"


def rel(item):
    key, (repo, tag) = item
    r = subprocess.run(["gh", "api", f"repos/{repo}/releases/tags/{tag}"], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", shell=True)
    if r.returncode:
        return f"{key:20s} FAIL gh"
    j = json.loads(r.stdout)
    (OUT / f"{key}.txt").write_text(j.get("body") or "", encoding="utf-8")
    return f"{key:20s} ok   published_at={j['published_at']} {j['html_url']}"


keys = set(sys.argv[1:])
with ThreadPoolExecutor(8) as ex:
    for line in ex.map(page, [(k, v) for k, v in PAGES.items() if not keys or k in keys]):
        print(line)
    for line in ex.map(rel, [(k, v) for k, v in RELEASES.items() if not keys or k in keys]):
        print(line)
