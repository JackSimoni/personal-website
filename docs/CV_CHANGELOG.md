# CV changelog

**Date:** Dec 17, 2026
**Starting point:** `Jack_Simoni_CV_May2026_Public-3.pdf`
**Result:** `public/Jack_Simoni_CV.pdf` (source: `cv/Jack_Simoni_CV.tex`)

The new PDF was rebuilt in LaTeX to match the layout of the original (same sections, order, and wording). I compared
the old and new text word by word. Only the changes below were made. Rows 7 to 9 were added after you confirmed
the end dates.

## Changes made

| # | Where | Before | After | Why |
| --- | --- | --- | --- | --- |
| 1 | Education | Ph.D. Physics (Incoming) | Ph.D. Physics | You started in Aug 2026. |
| 2 | Publications, PRL | "Physical Review Letters (Submitted for review)" | "Physical Review Letters 137, 111804 (2026), Editors' Suggestion", plus DOI link | Published 11 Sep 2026. |
| 3 | Publications, Universe | "Universe (Submitted for review)" | "Universe 12(7), 192 (2026)", plus DOI link | Published in the July 2026 issue. |
| 4 | Collaboration presentations (HIGP meeting) | "on behalf on behalf of" | "on behalf of" | Typo (repeated words). |
| 5 | Collaboration presentations (HIGP meeting) | "Powerpoint Presentation" | "PowerPoint Presentation" | Capitalization matched to the other entries. |
| 6 | Honors and awards | "KAKOS Endowed Chair Grant" | "Kakos Endowed Chair Grant" | Matches "Kakos" everywhere else. |
| 7 | Research experience, Hubble tension research | Sep 2025 to Present | Sep 2025 to May 2026 | Confirmed by you. |
| 8 | Teaching experience, SPS Community Outreach Coordinator | Aug 2025 to Present | Aug 2025 to May 2026 | Confirmed by you. |
| 9 | Community engagement, Admissions Champion | Nov 2023 to Present | Nov 2023 to May 2026 | Confirmed by you. |

On the website: both papers now show as published, with DOI links and the Editors' Suggestion note on the PRL paper
(`src/data/site.ts`, `src/pages/publications.astro`). The About, Research, and CV pages were updated to match: they
link to both papers, say the ATLAS measurement found "strong evidence" of entanglement (the journal's own wording,
instead of my earlier "first observation"), and the CV page gives ATLAS years as 2023 to 2025 to match the PDF.

## What I checked (sources)

- **PRL paper:** Phys. Rev. Lett. 137, 111804, published 11 Sep 2026, DOI 10.1103/y1nh-1b82. The journal page shows an
  "Editors' Suggestion" badge. https://journals.aps.org/prl/abstract/10.1103/y1nh-1b82. INSPIRE also lists it as
  published, report number CERN-EP-2026-061: https://inspirehep.net/literature/3136105
- **Universe paper:** Universe 2026, 12(7), 192, DOI 10.3390/universe12070192 (MDPI, July 2026 issue):
  https://doi.org/10.3390/universe12070192
- **AI white paper:** still listed on arXiv only (Version 1.00, Feb 2026). Left as is.
- Note: the arXiv page for the Universe paper (v3, Jun 2026) did not yet show a journal reference when checked. You
  can add one from your arXiv account.

## Not changed

1. **Cornell details.** The CV doesn't mention your group or advisor. Add them when you have them.
2. **ATLAS support note entry.** Left as is: you're credited by name on it, so the entry stays. It lists internal ATLAS
   note numbers (ATL-COM-PHYS-...), which aren't publicly accessible. If you want to be sure it's fine to list on a
   public CV, a quick question to your analysis contacts or the ATLAS publication committee would settle it.
   The line "Contributor to journal article ATL-COM-PHYS-2025-1011" refers to the internal draft of the paper that is
   now published as the PRL article.
3. **Source file.** `cv/Jack_Simoni_CV.tex` is my reconstruction. If you keep your own LaTeX source (for example on
   Overleaf), you may prefer to apply the nine edits above there and export the PDF yourself.
