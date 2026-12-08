import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';
import tailwindcss from '@tailwindcss/vite';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  site: 'https://bevelic.dev',
  output: 'static',
  outDir: './public',
  publicDir: './static',
  trailingSlash: 'always',
  vite: { plugins: [tailwindcss()] },
  integrations: [mdx(), sitemap({
    filter: (url) => !/\/(?:settings|tags|categories)(?:\/|$)/.test(new URL(url).pathname),
  })],
  markdown: { shikiConfig: { theme: 'github-dark' } },
});
