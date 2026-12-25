"use client";
import type { CSSProperties } from "react";
import { ImagesProvider } from "@/lib/images";
import { registry } from "@/sections/registry";
import type { Page } from "@/content";

// Renders a composition: token set + ordered primitives with their content.
// A business's own brand colour overrides the token set's accent.
function brandStyle(brand: Page["brand"]): CSSProperties | undefined {
  return brand ? ({ "--accent": brand.accent, "--on-accent": brand.onAccent } as CSSProperties) : undefined;
}

export default function Composition({ page }: { page: Page }) {
  return (
    <div data-tokens={page.tokens} style={brandStyle(page.brand)} className="bg-bg font-copy text-ink">
      <ImagesProvider value={page.images}>
        {page.sections.map((s) => {
          const C = registry[s.id];
          if (!C) throw new Error(`Unknown primitive: ${s.id}`);
          return <div key={s.id} data-ref-order={s.ref} className="contents"><C c={s.content} /></div>;
        })}
      </ImagesProvider>
    </div>
  );
}
