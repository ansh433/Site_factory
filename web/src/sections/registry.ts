// Primitive registry: primitive id (as in /sections/index.md) → React component.
import type { ComponentType } from "react";
import Nav from "./nav-azure-horizon-01-01";
import Hero from "./hero-azure-horizon-01-01";
import Manifesto from "./manifesto-azure-horizon-01-01";
import Features from "./features-azure-horizon-01-01";
import Process from "./process-azure-horizon-01-01";
import Directory from "./directory-azure-horizon-01-01";
import CaseStudy from "./case-study-azure-horizon-01-01";
import Credibility from "./credibility-azure-horizon-01-01";
import Press from "./press-azure-horizon-01-01";
import Footer from "./footer-azure-horizon-01-01";

export const registry: Record<string, ComponentType<{ c: any }>> = {
  "nav-azure-horizon-01-01": Nav,
  "hero-azure-horizon-01-01": Hero,
  "manifesto-azure-horizon-01-01": Manifesto,
  "features-azure-horizon-01-01": Features,
  "process-azure-horizon-01-01": Process,
  "directory-azure-horizon-01-01": Directory,
  "case-study-azure-horizon-01-01": CaseStudy,
  "credibility-azure-horizon-01-01": Credibility,
  "press-azure-horizon-01-01": Press,
  "footer-azure-horizon-01-01": Footer,
};
