import React from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

import type { EvidenceCell } from "../lib/briefs";

function sourceHost(uri: string) {
  try {
    const url = new URL(uri);
    return ["https:", "http:"].includes(url.protocol) ? url.hostname : "";
  } catch {
    return "";
  }
}

function issueLink(href: string | undefined, week?: string) {
  if (!href || !week || /^(?:[a-z]+:|[\/#?])/i.test(href)) return href;
  const base = "https://github.com/AthenaTheOwl/ai-field-brief/blob/main";
  const file = new URL(href, `${base}/briefs/${week}/brief.md`);
  const local = /^\/AthenaTheOwl\/ai-field-brief\/blob\/main\/briefs\/(\d{4}-W\d{2})\/brief\.md$/.exec(file.pathname);
  return local && !file.hash ? `/briefs/${local[1]}` : file.href;
}

function EvidenceNotes({ cells }: { cells: EvidenceCell[] }) {
  const sources = new Set(cells.flatMap((cell) => cell.source_refs.map((ref) => ref.uri)));
  return (
    <details className="not-prose my-5 rounded-md border border-neutral-300 text-sm dark:border-neutral-700">
      <summary className="cursor-pointer px-4 py-3 font-medium">
        Inspect the evidence · {cells.length} {cells.length === 1 ? "note" : "notes"} from{" "}
        {sources.size} {sources.size === 1 ? "source" : "sources"}
      </summary>
      {cells.map((cell) => (
        <section className="space-y-2 border-t border-neutral-200 px-4 py-3 dark:border-neutral-800" key={cell.id}>
          <h4 className="font-semibold capitalize">{cell.lens_id.replaceAll("_", " ")}</h4>
          <p className="leading-relaxed">{cell.content}</p>
          {cell.source_refs.map((ref, index) => (
            <div key={index} className="break-words border-l-2 border-neutral-300 pl-3 dark:border-neutral-700">
              <p>{ref.ref_type === "quote" ? `“${ref.quote_or_span}”` : ref.quote_or_span}</p>
              {sourceHost(ref.uri) && (
                <a className="underline underline-offset-2" href={ref.uri} target="_blank" rel="noopener noreferrer">
                  {sourceHost(ref.uri)} ↗
                </a>
              )}
            </div>
          ))}
          <code className="block break-all text-xs text-neutral-500">{cell.id}</code>
        </section>
      ))}
    </details>
  );
}

interface BriefMarkdownProps {
  week?: string;
  evidence?: ReadonlyMap<string, EvidenceCell>;
  source: string;
}

/**
 * Renders the body of a brief into prose. Strips publish metadata and the
 * leading H1 so the page template owns the title rendering.
 */
export function stripBriefChrome(source: string): string {
  return source
    .replace(/^\s*<!--[\s\S]*?-->\s*/, "")
    .replace(/^#\s+.+?\n+/, "");
}

export function BriefMarkdown({ source, evidence, week }: BriefMarkdownProps) {
  const body = stripBriefChrome(source);
  return (
    <article className="prose prose-neutral prose-lg dark:prose-invert max-w-none">
      <ReactMarkdown
        remarkPlugins={[remarkGfm]}
        components={{
          p: ({ node, children }) => {
            const position = node?.position;
            if (position && evidence?.size) {
              const raw = body.slice(position.start.offset, position.end.offset);
              const match = /^\*\*Evidence:\*\*\s+(.+)$/.exec(raw.trim());
              if (match?.[1]) {
                const ids = match[1].split(/,\s*/).map((id) => id.replaceAll("`", "").trim());
                const cells = ids.map((id) => evidence.get(id));
                // Preserve the original reference line whenever we cannot resolve it in full.
                if (cells.every((cell): cell is EvidenceCell => cell !== undefined)) {
                  return <EvidenceNotes cells={cells} />;
                }
              }
            }
            return <p>{children}</p>;
          },
          a: ({ href: raw, children, node: _node, ...rest }) => {
            const href = issueLink(raw, week);
            return (
            <a
              href={href}
              target={href?.startsWith("http") ? "_blank" : undefined}
              rel={href?.startsWith("http") ? "noopener noreferrer" : undefined}
              {...rest}
            >
              {children}
            </a>
            );
          },
          table: ({ children, ...rest }) => (
            <div className="my-8 max-w-full overflow-x-auto">
              <table className="min-w-[44rem]" {...rest}>
                {children}
              </table>
            </div>
          ),
        }}
      >
        {body}
      </ReactMarkdown>
    </article>
  );
}
