"""W52: fetch the shortlisted primaries in full to .tmp/w52/prim/<key>.txt (stripped text) and .raw (HTML), and GitHub
release bodies via the API to .tmp/w52/prim/<key>.txt. Prints the page's own date fields for re-dating."""
import html, json, re, subprocess, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).parents[2]
OUT = ROOT / ".tmp/w52/prim"
OUT.mkdir(parents=True, exist_ok=True)
PAGES = {'metr-control': 'https://metr.org/blog/2026-12-22-anthropic-control-assessment/',
    'metr-align': 'https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/',
    'oai-eim1': 'https://openai.com/index/surprising-agent-behavior-in-eim1/',
    'oai-safety-cases': 'https://openai.com/index/openai-safety-cases-update/',
    'oai-misalign-framework': 'https://openai.com/index/model-misalignment-reporting-framework/',
    'oai-sol': 'https://openai.com/index/introducing-gpt-6-1-sol/',
    'oai-model-notes': 'https://help.openai.com/en/articles/9624314-model-release-notes',
    'oai-voyager': 'https://openai.com/index/voyager/',
    'oai-cyber': 'https://openai.com/index/introducing-gpt-6-2-cyber/',
    'ant-research': 'https://www.anthropic.com/research/ai-changing-ai-research',
    'ant-speed': 'https://www.anthropic.com/news/piloting-a-speed-limit',
    'ant-opus56': 'https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6',
    'ant-constitution': 'https://www.anthropic.com/news/updating-claudes-constitution',
    'claude-opus56-guide': 'https://claude.dev/blog/getting-the-most-out-of-opus-5-6/',
    'claude-resumption': 'https://platform.claude.com/docs/en/build-with-claude/resumption',
    'dm-oversight': 'https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/',
    'meta-pqc': 'https://engineering.fb.com/2026/12/21/security/accelerating-metas-migration-to-post-quantum-cryptography/',
    'cf-attacks': 'https://blog.cloudflare.com/defending-against-ai-powered-cyber-attacks/',
    'gcloud-spanner': 'https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner',
    'tesseract': 'https://tesseract.dev/reports/coding-agents/',
    'simonw-56': 'https://simonwillison.net/2026/Dec/21/claude-5-6/',
    'vercel-mcp-obs': 'https://vercel.com/changelog/mcp-observability-now-shows-response-sizes',
    'vercel-batch': 'https://vercel.com/changelog/batch-processing-now-available-on-ai-gateway',
    'arxiv-trust-verify': 'https://arxiv.org/html/2612.34106v1',
    'abs-trust-verify': 'https://arxiv.org/abs/2612.34106',
    'arxiv-reward-hack': 'https://arxiv.org/html/2612.35224v1',
    'abs-reward-hack': 'https://arxiv.org/abs/2612.35224',
    'arxiv-hydra': 'https://arxiv.org/html/2612.35149v1',
    'abs-hydra': 'https://arxiv.org/abs/2612.35149'}
RELEASES = {'claude-code-v2.1.354': ('anthropics/claude-code', 'v2.1.354'),
    'claude-code-v2.1.355': ('anthropics/claude-code', 'v2.1.355'),
    'claude-code-v2.1.356': ('anthropics/claude-code', 'v2.1.356'),
    'claude-code-v2.1.357': ('anthropics/claude-code', 'v2.1.357'),
    'claude-code-v2.1.358': ('anthropics/claude-code', 'v2.1.358'),
    'codex-rust-v0.180.0': ('openai/codex', 'rust-v0.180.0'),
    'openai-agents-python-v0.30.0': ('openai/openai-agents-python', 'v0.30.0'),
    'openai-agents-python-v0.29.0': ('openai/openai-agents-python', 'v0.29.0'),
    'pydantic-ai-v2.84.0': ('pydantic/pydantic-ai', 'v2.84.0'),
    'pydantic-ai-v2.83.0': ('pydantic/pydantic-ai', 'v2.83.0'),
    'litellm-v1.115.0': ('BerriAI/litellm', 'v1.115.0'),
    'litellm-v1.115.1': ('BerriAI/litellm', 'v1.115.1'),
    'langgraph-1.3.6': ('langchain-ai/langgraph', '1.3.6'),
    'langgraph-checkpoint-4.4.2': ('langchain-ai/langgraph', 'checkpoint==4.4.2'),
    'deepagents-deepagents-code-0.2.28': ('langchain-ai/deepagents', 'deepagents-code==0.2.28'),
    'deepagents-deepagents-code-0.2.29': ('langchain-ai/deepagents', 'deepagents-code==0.2.29'),
    'deepagents-deepagents-code-0.2.30': ('langchain-ai/deepagents', 'deepagents-code==0.2.30'),
    'deepagents-deepagents-0.7.54': ('langchain-ai/deepagents', 'deepagents==0.7.54'),
    'deepagents-deepagents-0.7.55': ('langchain-ai/deepagents', 'deepagents==0.7.55'),
    'deepagents-deepagents-0.7.56': ('langchain-ai/deepagents', 'deepagents==0.7.56'),
    'python-sdk-v2.4.1': ('modelcontextprotocol/python-sdk', 'v2.4.1'),
    'langchain-langchain-1.7.1': ('langchain-ai/langchain', 'langchain==1.7.1'),
    'langchain-langchain-core-1.9.6': ('langchain-ai/langchain', 'langchain-core==1.9.6'),
    'langchain-langchain-anthropic-1.9.3': ('langchain-ai/langchain', 'langchain-anthropic==1.9.3'),
    'anthropic-sdk-python-v2.24.0': ('anthropics/anthropic-sdk-python', 'v2.24.0'),
    'anthropic-sdk-python-v2.25.0': ('anthropics/anthropic-sdk-python', 'v2.25.0'),
    'claude-agent-sdk-python-v0.2.201': ('anthropics/claude-agent-sdk-python', 'v0.2.201'),
    'claude-agent-sdk-python-v0.2.202': ('anthropics/claude-agent-sdk-python', 'v0.2.202'),
    'claude-agent-sdk-python-v0.2.203': ('anthropics/claude-agent-sdk-python', 'v0.2.203'),
    'claude-agent-sdk-python-v0.2.204': ('anthropics/claude-agent-sdk-python', 'v0.2.204'),
    'claude-agent-sdk-python-v0.2.205': ('anthropics/claude-agent-sdk-python', 'v0.2.205'),
    'sdk-python-python-v1.71.0': ('strands-agents/sdk-python', 'python/v1.71.0'),
    'sdk-python-harness-cli-v0.7.2': ('strands-agents/sdk-python', 'harness-cli/v0.7.2'),
    'crewai-1.15.54': ('crewAIInc/crewAI', '1.15.54'),
    'agents-agents-0.38.0': ('cloudflare/agents', 'agents@0.38.0'),
    'agents-agents-0.38.1': ('cloudflare/agents', 'agents@0.38.1'),
    'openai-agents-js-openai-agents-0.25.0': ('openai/openai-agents-js', '@openai/agents@0.25.0'),
    'smolagents-v1.26.2': ('huggingface/smolagents', 'v1.26.2'),
    'langfuse-v4.105.0': ('langfuse/langfuse', 'v4.105.0'),
    'braintrust-sdk-braintrust-4.4.0': ('braintrustdata/braintrust-sdk', 'braintrust@4.4.0'),
    'e2b-e2b-python-sdk-2.68.1': ('e2b-dev/E2B', '@e2b/python-sdk@2.68.1')}


def page(item):
    key, url = item
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"})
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
