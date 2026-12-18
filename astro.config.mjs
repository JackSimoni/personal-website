import { defineConfig } from 'astro/config';
import { unified } from '@astrojs/markdown-remark';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';

// Set `site` to your real address once you have one, e.g. 'https://jacksimoni.com'
export default defineConfig({
  markdown: {
    // The `unified` processor is what lets us use LaTeX math (remark-math + KaTeX).
    processor: unified({
      remarkPlugins: [remarkMath],
      rehypePlugins: [rehypeKatex],
    }),
  },
});
