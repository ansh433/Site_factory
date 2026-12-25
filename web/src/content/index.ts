import theme from "./dawn-ridge-01.json";
import saas from "./saas-premium.json";
import accounting from "./accounting-premium.json";
import agency from "./agency-premium.json";
import interiors from "./interiors-premium.json";
import cinderGallery from "./cinder-gallery-01.json";

// ref: the block numbers in the reference's layout-phone.json that this section rebuilds
export type SectionData = { id: string; ref?: string; content: Record<string, any> };
export type Page = {
  slug: string; title: string; description: string; tokens: string;
  images: Record<string, string>; sections: SectionData[];
  brand?: { accent: string; onAccent: string };
};

export const pages: Page[] = [theme, saas, accounting, agency, cinderGallery, interiors] as unknown as Page[];
export const getPage = (slug: string) => pages.find((p) => p.slug === slug);
