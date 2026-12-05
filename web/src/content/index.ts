import theme from "./dawn-ridge-01.json";
import saas from "./saas-premium.json";
import accounting from "./accounting-premium.json";
import agency from "./agency-premium.json";

export type SectionData = { id: string; content: Record<string, any> };
export type Page = {
  slug: string; title: string; description: string; tokens: string;
  images: Record<string, string>; sections: SectionData[];
};

export const pages: Page[] = [theme, saas, accounting, agency] as unknown as Page[];
export const getPage = (slug: string) => pages.find((p) => p.slug === slug);
