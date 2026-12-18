# Jack Simoni: personal website

Built with [Astro](https://astro.build). Pages are plain files, blog posts are Markdown, and the site builds to
static HTML you can host for free.

## First-time setup (Windows)

1. Install **Node.js** (the LTS version) from https://nodejs.org.
2. Open a terminal in this folder (in File Explorer: click the address bar, type `cmd`, press Enter).
3. Run:

```
npm install
npm run dev
```

4. Open http://localhost:4321 in your browser. The site updates as you edit files.

Other commands: `npm run build` (make the final site in `dist/`) and `npm run preview` (look at that build).

## Writing blog posts

Posts are Markdown files in `src/content/blog/`. Each starts with a block of settings:

```
---
title: 'My post title'
description: 'One line summary (optional)'
pubDate: 2026-12-17
tags: ['entanglement']
draft: true
---
```

- `draft: true` (the default if you leave it out) means **private**. The post shows up with a "Draft" badge when you run
  `npm run dev` on your own computer, and is **never included in the live site**.
- To publish, change it to `draft: false`, save, and deploy.
- Math works: `$E = mc^2$` inline, or `$$ ... $$` on its own lines.

Note: if your repository is public on GitHub, the *text* of drafts is visible in the repo even though it isn't on the
website. Use a private repository if drafts need to stay fully private.

## Where things live

| To change | Edit |
| --- | --- |
| Name, tagline, email, links, nav, publication list | `src/data/site.ts` |
| Page text (About, Research, CV, Contact) | `src/pages/*.astro` |
| Colors and fonts | `src/styles/global.css` (variables at the top) |
| Home page animation | the `<script>` at the bottom of `src/pages/index.astro` |
| CV PDF | replace `public/Jack_Simoni_CV.pdf` |

## To do before going live

- Add your Cornell group or advisor to the CV when you have it (see `docs/CV_CHANGELOG.md`). To update the CV, edit `cv/Jack_Simoni_CV.tex`, rebuild it, and copy the PDF to `public/`.
- Add your Cornell group/advisor to the About page (marked with a TODO comment).
- Paper statuses in `src/data/site.ts` were checked on Dec 17, 2026. Re-check when anything changes.
- Check anything about ATLAS work against the collaboration's publication and outreach guidelines.
- Add your Cornell email, Google Scholar, or ORCID on the Contact page if you want them.

## Putting it online (free)

1. Create a **private** repository on GitHub and push this folder to it.
2. On Cloudflare Pages (or Netlify), connect the repository. Build command: `npm run build`. Output folder: `dist`.
3. Every push rebuilds the site. Add a custom domain later in the host's settings.
