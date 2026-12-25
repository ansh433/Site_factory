import type { ReactNode } from "react";
import { Badge, Button, Card, Field, Grid, Heading, Section } from "@/components/kit";
import { pages } from "@/content";

// One page per token set showing its whole design system, for review and for building new sections.
export const dynamicParams = false;
export function generateStaticParams() {
  return [...new Set(pages.map((page) => page.tokens))].map((set) => ({ set }));
}

const COLORS = ["--bg", "--surface", "--text", "--muted", "--accent", "--on-accent", "--accent-2", "--border"];
const TEXT_STYLES = ["t-display", "t-h2", "t-h3", "t-lead", "t-body", "t-small", "t-label", "t-button"];

function Swatch({ variable }: { variable: string }) {
  return (
    <div className="grid gap-2">
      <div className="h-20 rounded-tk-sm border border-line" style={{ background: `var(${variable})` }} />
      <code className="t-small text-muted">{variable}</code>
    </div>
  );
}

function Row({ children }: { children: ReactNode }) {
  return <div className="flex flex-wrap items-center gap-4">{children}</div>;
}

export default async function SystemPage({ params }: { params: Promise<{ set: string }> }) {
  const { set } = await params;
  return (
    <main data-tokens={set} className="bg-bg text-ink">
      <Section>
        <Heading isPageTitle label="Design system" title={set} lead="Every new section is built from the pieces on this page." />
        <div className="grid grid-cols-2 gap-4 min-[760px]:grid-cols-4">{COLORS.map((variable) => <Swatch key={variable} variable={variable} />)}</div>
      </Section>
      <Section tone="surface">
        <Heading title="Typography" />
        <div className="grid gap-6">
          {TEXT_STYLES.map((style) => (
            <div key={style} className="grid gap-1 border-b border-line pb-6">
              <code className="t-small text-muted">{style}</code>
              <p className={style}>The quick brown fox jumps over the lazy dog</p>
            </div>
          ))}
        </div>
      </Section>
      {(["page", "dark", "accent"] as const).map((tone) => (
        <Section key={tone} tone={tone}>
          <Heading label={`Tone: ${tone}`} title="Buttons, cards, badges and fields" lead="The same pieces adapt to each background." />
          <Row><Button>Primary</Button><Button variant="secondary">Secondary</Button><Badge>Badge</Badge></Row>
          <div className="h-8" />
          <Grid>
            <Card><h3 className="t-h3">Card</h3><p className="t-body mt-2 text-muted">Body text inside a card.</p></Card>
            <Card featured><h3 className="t-h3">Featured card</h3><p className="t-body mt-2 text-muted">One per group at most.</p></Card>
            <Card><Field label="Email" type="email" name="email" /></Card>
          </Grid>
        </Section>
      ))}
    </main>
  );
}
