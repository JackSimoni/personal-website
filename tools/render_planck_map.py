"""Render the Planck SMICA CMB map used on the Research page.

Run once, by hand, when you want to regenerate public/images/planck-smica-mollweide.webp.
It is NOT part of the site build.

Setup:   pip install healpy astropy pillow numpy
Data:    download the file below (about 384 MB) from the Planck Legacy Archive mirror at IRSA:
  https://irsa.ipac.caltech.edu/data/Planck/release_3/all-sky-maps/maps/component-maps/cmb/COM_CMB_IQU-smica-nosz_2048_R3.00_full.fits
Usage:   python tools/render_planck_map.py path/to/COM_CMB_IQU-smica-nosz_2048_R3.00_full.fits out.webp

What it does (see docs/PLANCK_MAP_NOTES.md for the reasoning):
  1. Reads the temperature column (I_STOKES, units K_CMB, Galactic coordinates) and converts to microkelvin.
  2. Averages the map down to HEALPix Nside=512 (about 7 arcmin pixels), which is plenty for a 1600 px wide web image.
  3. Projects onto a Mollweide ellipse (Galactic longitude increasing to the left, the usual convention).
  4. Colors the range +-300 microkelvin with a Planck-style blue-to-red ramp.
  5. Masks the band |b| < 4 degrees (foreground emission from the Milky Way) in gray.
  6. Renders at 2x and downsamples for smooth edges, then saves as WebP with transparency outside the ellipse.
"""
import sys

import healpy as hp
import numpy as np
from astropy.io import fits  # noqa: F401  (healpy uses it to read the file)
from PIL import Image

src, dst = sys.argv[1], sys.argv[2]

m = hp.read_map(src, field=0, dtype=np.float64) * 1e6  # K_CMB -> microkelvin; read_map returns RING ordering
m = hp.ud_grade(m, 512)

OUT_W, OUT_H, SS = 1600, 800, 2
W, H = OUT_W * SS, OUT_H * SS
S2 = np.sqrt(2)
X = ((np.arange(W) + 0.5) / W * 2 - 1) * 2 * S2
Y = (1 - (np.arange(H) + 0.5) / H * 2) * S2
XX, YY = np.meshgrid(X, Y)
inside = (XX**2 / 8 + YY**2 / 2) <= 1

# Inverse Mollweide projection.
theta = np.arcsin(np.clip(YY / S2, -1, 1))
lat = np.arcsin(np.clip((2 * theta + np.sin(2 * theta)) / np.pi, -1, 1))
ct = np.cos(theta)
lon = np.where(ct > 1e-9, np.pi * XX / (2 * S2 * np.maximum(ct, 1e-9)), 0.0)
glon, glat = np.degrees(-lon), np.degrees(lat)

val = np.zeros((H, W))
val[inside] = hp.get_interp_val(m, np.radians(90 - glat[inside]), np.radians(glon[inside] % 360))

stops = [(0, (0, 0, 100)), (0.2, (0, 70, 255)), (0.4, (120, 200, 255)), (0.5, (255, 255, 235)),
         (0.65, (255, 210, 60)), (0.82, (235, 60, 20)), (1, (100, 0, 0))]
xs = [s[0] for s in stops]
t = np.clip(0.5 + val / 600.0, 0, 1)  # +-300 microkelvin
rgb = np.stack([np.interp(t, xs, [s[1][c] for s in stops]) for c in range(3)], axis=-1)
rgb[inside & (np.abs(glat) < 4.0)] = (52, 58, 84)  # Galactic plane mask

img = np.dstack([rgb, np.where(inside, 255, 0)]).astype(np.uint8)
Image.fromarray(img, "RGBA").resize((OUT_W, OUT_H), Image.LANCZOS).save(dst, quality=82, method=6)
print("saved", dst)
