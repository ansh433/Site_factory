import type { Metadata } from "next";
import { notFound } from "next/navigation";
import Composition from "@/components/Composition";
import { getPage, pages } from "@/content";

export const dynamicParams = false;
export function generateStaticParams() {
  return pages.map((p) => ({ slug: p.slug }));
}

export async function generateMetadata({ params }: { params: Promise<{ slug: string }> }): Promise<Metadata> {
  const p = getPage((await params).slug);
  return p ? { title: p.title, description: p.description } : {};
}

export default async function DemoPage({ params }: { params: Promise<{ slug: string }> }) {
  const page = getPage((await params).slug);
  if (!page) notFound();
  return <Composition page={page} />;
}
