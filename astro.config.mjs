import { defineConfig } from 'astro/config';
import { unified } from '@astrojs/markdown-remark';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';

// Live address; change if you add a custom domain.
export default defineConfig({
  site: 'https://personal-website.jacksimoni2504.workers.dev',
  markdown: {
    // The `unified` processor is what lets us use LaTeX math (remark-math + KaTeX).
    processor: unified({
      remarkPlugins: [remarkMath],
      rehypePlugins: [rehypeKatex],
    }),
  },
});
