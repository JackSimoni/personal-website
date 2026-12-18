// Edit this file to change details that appear across the whole site.

export const site = {
  name: 'Jack Simoni',
  tagline:
    'Physics PhD student at Cornell, studying quantum entanglement at colliders and the cosmology of the early universe.',
  // The address is split so it never appears as plain text in the page source.
  email: { user: 'jacksimoni2504', domain: 'gmail.com' },
  github: 'https://github.com/jacksimoni',
  orcid: 'https://orcid.org/0009-0007-4730-7236',
  inspire: 'https://inspirehep.net/authors/3111397',
  cvFile: '/Jack_Simoni_CV.pdf',
  nav: [
    { label: 'About', href: '/about/' },
    { label: 'Research', href: '/research/' },
    { label: 'Publications', href: '/publications/' },
    { label: 'Blog', href: '/blog/' },
    { label: 'CV', href: '/cv/' },
    { label: 'Contact', href: '/contact/' },
  ],
};

export type Publication = {
  title: string;
  authors: string;
  venue: string;
  status: string;
  arxiv?: string;
  doi?: string;
};

// Statuses last checked Dec 17, 2026 against the journals' own pages. Update as things change.
export const publications: Publication[] = [
  {
    title: 'Measurements of Z-boson pair entanglement in decays of Higgs bosons at the ATLAS experiment',
    authors: 'ATLAS Collaboration (contributor)',
    venue: 'Physical Review Letters 137, 111804 (2026)',
    status: "Published \u00b7 Editors' Suggestion",
    arxiv: '2603.26463',
    doi: '10.1103/y1nh-1b82',
  },
  {
    title: 'Hubble Tension as an Effect of Horizon Entanglement Nonequilibrium',
    authors: 'A. Sakharov, R. Konoplich, M. Gogberashvili, J. Simoni',
    venue: 'Universe 12(7), 192 (2026)',
    status: 'Published',
    arxiv: '2601.17938',
    doi: '10.3390/universe12070192',
  },
  {
    title: 'Building an AI-native Research Ecosystem for Experimental Particle Physics: A Community Vision',
    authors: 'White paper',
    venue: 'arXiv preprint',
    status: 'Preprint',
    arxiv: '2602.17582',
  },
  {
    title:
      'Probing quantum entanglement in the H \u2192 ZZ \u2192 \u2113\u2113\u2113\u2113 process in pp collisions at \u221As = 13 TeV with the ATLAS experiment',
    authors: 'ATLAS Collaboration (coauthor)',
    venue: 'ATLAS support note ATL-COM-PHYS-2025-094',
    status: 'Collaboration note',
  },
];
