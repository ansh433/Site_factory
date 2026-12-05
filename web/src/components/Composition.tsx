"use client";
import { ImagesProvider } from "@/lib/images";
import { registry } from "@/sections/registry";
import type { Page } from "@/content";

// Renders a composition: token set + ordered primitives with their content.
export default function Composition({ page }: { page: Page }) {
  return (
    <div data-tokens={page.tokens} className="bg-bg font-copy text-ink">
      <ImagesProvider value={page.images}>
        {page.sections.map((s) => {
          const C = registry[s.id];
          if (!C) throw new Error(`Unknown primitive: ${s.id}`);
          return <C key={s.id} c={s.content} />;
        })}
      </ImagesProvider>
    </div>
  );
}
