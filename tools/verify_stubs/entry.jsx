import React from "react";
import { renderToStaticMarkup } from "react-dom/server";
import Composition from "@/components/Composition";
import { getPage } from "@/content";
export function render(slug) { return renderToStaticMarkup(<Composition page={getPage(slug)} />); }
