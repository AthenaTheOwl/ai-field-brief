import Link from "next/link";
import { formatBriefActivity, listBriefs } from "../lib/briefs";
import { SiteFooter, SiteNav } from "../components/SiteNav";

export const dynamic = "force-static";
export const revalidate = false;

export default function HomePage() {
  const briefs = listBriefs();
  const latest = briefs[0];

  return (
    <div className="min-h-screen bg-white text-neutral-900 dark:bg-neutral-950 dark:text-neutral-100">
      <SiteNav tagline="weekly AI digest with concrete moves" />
      <main className="mx-auto max-w-3xl space-y-12 px-4 py-12">
        <header className="space-y-3">
          <h1 className="text-4xl font-semibold tracking-tight">AI Field Brief</h1>
          <p className="text-lg text-neutral-700 dark:text-neutral-200">
            A weekly letter about building with AI. Pick a claim, open the evidence beside it,
            and try the test on your own system.
          </p>
        </header>

        {latest ? (
          <section className="space-y-3 rounded border border-neutral-200 p-6 dark:border-neutral-800">
            <div className="text-xs uppercase tracking-wide text-neutral-500">
              latest · {latest.week}
              {latest.date ? ` · ${latest.date}` : ""}
            </div>
            <h2 className="text-2xl font-medium">
              <Link href={`/briefs/${latest.week}`} className="hover:underline">
                {latest.title}
              </Link>
            </h2>
            <p className="text-sm text-neutral-600 dark:text-neutral-300">
              {latest.meta?.summary || formatBriefActivity(latest.meta)}
            </p>
            <p>
              <Link
                href={`/briefs/${latest.week}`}
                className="text-sm font-medium hover:underline"
              >
                Read the issue →
              </Link>
            </p>
          </section>
        ) : null}

        <section className="space-y-3">
          <h3 className="text-sm font-medium uppercase tracking-wide text-neutral-500">
            what's in the archive
          </h3>
          <ul className="space-y-2 text-neutral-700 dark:text-neutral-200">
            {briefs.slice(1, 11).map((b) => (
              <li key={b.week}>
                <Link
                  href={`/briefs/${b.week}`}
                  className="hover:underline"
                >
                  <span className="font-mono text-sm text-neutral-500">
                    {b.week}
                  </span>{" "}
                  — {b.title}
                </Link>
              </li>
            ))}
          </ul>
          {briefs.length > 11 ? (
            <Link href="/briefs" className="text-sm hover:underline">
              see all {briefs.length} →
            </Link>
          ) : null}
        </section>

        <section className="space-y-2 text-sm text-neutral-600 dark:text-neutral-300">
          <h3 className="text-sm font-medium uppercase tracking-wide text-neutral-500">
            subscribe
          </h3>
          <p className="flex flex-wrap gap-x-4 gap-y-2">
            <a href="/feed.xml" className="hover:underline">
              RSS
            </a>
            <a href="/atom.xml" className="hover:underline">
              Atom
            </a>
            <a href="/feed.json" className="hover:underline">
              JSON Feed
            </a>
            <Link href="/ops/subscriber" className="hover:underline">
              Subscriber ops
            </Link>
            <Link href="/ops/sources" className="hover:underline">
              Source ops
            </Link>
          </p>
          <form
            action="/api/subscribe"
            method="post"
            className="flex flex-col gap-2 pt-2 sm:flex-row"
          >
            <label className="sr-only" htmlFor="email">
              Email address
            </label>
            <input
              id="email"
              name="email"
              type="email"
              required
              placeholder="you@example.com"
              className="min-w-0 flex-1 rounded border border-neutral-300 bg-white px-3 py-2 text-sm text-neutral-900 dark:border-neutral-700 dark:bg-neutral-900 dark:text-neutral-100"
            />
            <button
              type="submit"
              className="rounded border border-neutral-900 px-3 py-2 text-sm font-medium text-neutral-900 hover:bg-neutral-100 dark:border-neutral-100 dark:text-neutral-100 dark:hover:bg-neutral-900"
            >
              Email me Fridays
            </button>
          </form>
        </section>
      </main>
      <SiteFooter />
    </div>
  );
}
