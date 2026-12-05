import Link from "next/link";
import { pages } from "@/content";

// Library index: every theme and demo.
export default function Home() {
  return (
    <main className="wrap sec">
      <h1 className="h2 mb-10">Site Factory</h1>
      <ul className="grid gap-3">
        {pages.map((p) => (
          <li key={p.slug}>
            <Link href={`/${p.slug}/`} className="flex items-baseline justify-between gap-4 border-b border-line py-4 hover:text-accent">
              <span className="font-head text-2xl">{p.title}</span>
              <span className="text-sm text-muted">/{p.slug} · {p.tokens}</span>
            </Link>
          </li>
        ))}
      </ul>
    </main>
  );
}
