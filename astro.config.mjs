// @ts-check
import { defineConfig } from "astro/config";
import mdx from "@astrojs/mdx";
import sitemap from "@astrojs/sitemap";
import tailwindcss from "@tailwindcss/vite";

// https://astro.build/config
export default defineConfig({
  site: "https://danielmarko.com",
  redirects: { "/hai": "/lom/", "/sk/hai": "/sk/lom/" },
  trailingSlash: "ignore",
  i18n: {
    defaultLocale: "en",
    locales: ["en", "sk"],
    routing: {
      prefixDefaultLocale: false,
    },
  },
  integrations: [mdx(), sitemap()],
  vite: {
    plugins: [tailwindcss()],
  },
});
