import type { CSSProperties, ReactNode } from "react";

/* The building blocks for every section. Looks live in app/kit.css and the token set, never here.
   Compose new sections from these, plus the site's signature pieces listed in tokens/<set>.md. */

type Tone = "page" | "surface" | "dark" | "accent";

export function Section({ id, tone = "page", children }: { id?: string; tone?: Tone; children: ReactNode }) {
  return (
    <section id={id} data-tone={tone} className="kit-section">
      <div className="kit-container">{children}</div>
    </section>
  );
}

export function Heading({ label, title, lead, isPageTitle = false }: { label?: string; title: string; lead?: string; isPageTitle?: boolean }) {
  return (
    <header className="kit-heading">
      {label && <Badge>{label}</Badge>}
      {isPageTitle ? <h1 className="t-display">{title}</h1> : <h2 className="t-h2">{title}</h2>}
      {lead && <p className="t-lead">{lead}</p>}
    </header>
  );
}

export function Grid({ columns = 3, children }: { columns?: 1 | 2 | 3 | 4; children: ReactNode }) {
  return <div className="kit-grid" style={{ "--cols": columns } as CSSProperties}>{children}</div>;
}

export function Card({ featured = false, className = "", children }: { featured?: boolean; className?: string; children: ReactNode }) {
  return <article data-featured={featured || undefined} className={`kit-card ${className}`}>{children}</article>;
}

export function Button({ href = "#", variant, children }: { href?: string; variant?: "secondary"; children: ReactNode }) {
  return <a href={href} data-variant={variant} className="kit-button t-button">{children}</a>;
}

export function Badge({ children }: { children: ReactNode }) {
  return <span className="kit-badge t-label">{children}</span>;
}

export function Field({ label, type = "text", name }: { label: string; type?: "text" | "email" | "tel" | "textarea"; name: string }) {
  return (
    <label className="kit-field">
      <span className="t-small">{label}</span>
      {type === "textarea" ? <textarea name={name} rows={4} /> : <input type={type} name={name} />}
    </label>
  );
}
