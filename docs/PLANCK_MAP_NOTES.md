# Planck map notes

The Research page shows a real all-sky CMB map from ESA's Planck satellite, with a toggle for a synthetic sky.

## Source data

- **Product:** Planck 2018 (PR3) SMICA component-separated CMB map, SZ-cleaned ("nosz") version,
  `COM_CMB_IQU-smica-nosz_2048_R3.00_full.fits` (about 384 MB). Method: SMICA.
- **Where from:** the Planck Legacy Archive mirror at IRSA (Caltech):
  https://irsa.ipac.caltech.edu/data/Planck/release_3/all-sky-maps/maps/component-maps/cmb/
- **Downloaded:** Dec 17, 2026.
- **File facts checked:** temperature column `I_STOKES`, units `K_CMB`, HEALPix Nside 2048, nested ordering, Galactic
  coordinates. After conversion, the standard deviation of the map was about 109 microkelvin, as expected for the CMB.

## How the image was made

`tools/render_planck_map.py` does the processing (details are in its header):

- averaged down to Nside 512, then projected to a Mollweide ellipse (Galactic longitude increasing to the left);
- colors span plus and minus 300 microkelvin with a Planck-style blue-to-red ramp (my own approximation of that
  palette, not the official colormap file);
- the band within 4 degrees of the Galactic plane is masked in gray, because it is dominated by Milky Way emission
  rather than the CMB (the unmasked version shows a bright residual strip there);
- the 4 degree mask width is my choice, not an official Planck mask.

Output: `public/images/planck-smica-mollweide.webp` (1600 by 800, about 580 KB).

## Credit and caveats

- The caption credits "ESA and the Planck Collaboration". Check the Planck Legacy Archive's current data-use terms
  before publishing, and cite the Planck 2018 results (component separation, paper IV) if you want a formal reference.
- The image is reduced in resolution for the web and uses a custom color scale and mask, so it's an illustration,
  not a science product. Anyone wanting real analysis should use the original FITS file.
- The "Synthetic sky" view is a simplified random map generated in the browser. It is labeled as not real data.
