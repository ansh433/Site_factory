import type { NextConfig } from "next";

// Static export: every demo becomes plain files in /out, deployable anywhere (Vercel, Netlify, any host).
const nextConfig: NextConfig = {
  output: "export",
  images: { unoptimized: true },
  trailingSlash: true,
};

export default nextConfig;
