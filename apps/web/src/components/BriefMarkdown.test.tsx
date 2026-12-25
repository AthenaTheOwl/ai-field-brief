import { describe, expect, it } from "vitest";
import { createElement } from "react";
import { renderToStaticMarkup } from "react-dom/server";

import { BriefMarkdown, stripBriefChrome } from "./BriefMarkdown";

describe("stripBriefChrome", () => {
  it("removes publish metadata comments before stripping the page-owned H1", () => {
    const body = stripBriefChrome(`<!--
iso_week: 2026-W27
through_date: 2026-06-30
-->

# Frameworks are becoming the control plane for agent work

## Field thesis

The useful agent framework is no longer a prettier way to call a model.
`);

    expect(body).not.toContain("<!--");
    expect(body).not.toContain("iso_week");
    expect(body).not.toContain("# Frameworks are becoming");
    expect(body.trimStart()).toMatch(/^## Field thesis/);
  });

  it("keeps ordinary body headings intact", () => {
    const body = stripBriefChrome(`# Title

## Top signals

### 1. First signal
`);

    expect(body.trim()).toBe("## Top signals\n\n### 1. First signal");
  });

  it("contains wide tables in a horizontal scroll region", () => {
    const html = renderToStaticMarkup(
      createElement(BriefMarkdown, {
        source: "| Signal | Action |\n|---|---|\n| One | Test it |",
      }),
    );

    expect(html).toContain('class="my-8 max-w-full overflow-x-auto"');
    expect(html).toContain('class="min-w-[44rem]"');
  });
});

describe("evidence on issue pages", () => {
  const cell = {
    id: "MTRX-X", content: "Three trials received a verdict.", lens_id: "source_gist",
    source_refs: [{ uri: "https://example.org/record", ref_type: "chunk", quote_or_span: "Table 2" }],
  };
  const evidence = new Map([[cell.id, cell]]);
  function render(source: string) {
    return renderToStaticMarkup(createElement(BriefMarkdown, { source, evidence }));
  }

  it("shows the source locator, link and audit ID beside the claim", () => {
    const html = render("**Evidence:** MTRX-X");
    expect(html).toContain("Inspect the evidence");
    expect(html).toContain(cell.content);
    expect(html).toContain('href="https://example.org/record"');
    expect(html).toContain("Table 2");
    expect(html).toContain("MTRX-X");
  });

  it("routes older issues locally and sends files to the exact repository path", () => {
    const html = renderToStaticMarkup(createElement(BriefMarkdown, {
      week: "2026-W51",
      source: "[old](../2026-W48/brief.md) [data](evidence/table-2.csv) [script](../../scripts/replay.py)",
    }));
    expect(html).toContain('href="/briefs/2026-W48"');
    expect(html).toContain('blob/main/briefs/2026-W51/evidence/table-2.csv');
    expect(html).toContain('blob/main/scripts/replay.py');
  });

  it("keeps unresolved citations and code samples intact", () => {
    const html = render("**Evidence:** MTRX-X, MTRX-UNKNOWN\n\n```\n**Evidence:** MTRX-X\n```");
    expect(html).not.toContain("<details");
    expect(html).toContain("MTRX-X, MTRX-UNKNOWN");
    expect(html).toContain("<pre>");
  });
});
