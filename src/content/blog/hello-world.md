---
title: 'Hello, world'
description: 'A template post showing how writing and publishing works on this site.'
pubDate: 2026-12-17
tags: ['meta']
draft: true
---

This is a template post. It is a **draft**, so it only shows up when you run `npm run dev` on your own computer.
Visitors to the live site never see it.

## How publishing works

1. Create a new `.md` file in `src/content/blog/`.
2. Write your post below the front matter (the block between the `---` lines at the top).
3. Preview it with `npm run dev`. Drafts appear with a small "Draft" badge.
4. When it's ready, change `draft: true` to `draft: false` and push your changes. The site rebuilds and the post goes live.

## Writing math

Inline math goes between single dollar signs, like $E^2 = p^2c^2 + m^2c^4$.

Display equations get their own lines:

$$
|\Psi\rangle = \frac{1}{\sqrt{3}}\left(|{-}{-}\rangle + |00\rangle + |{+}{+}\rangle\right)
$$

Delete this post whenever you like.
