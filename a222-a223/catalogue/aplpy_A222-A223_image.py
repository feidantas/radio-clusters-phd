# -*- coding: utf-8 -*-
"""
Imagem do A222/A223 com APLpy

Imagem ótica (DSS) com contornos rádio (EVLA) e raio-X, e regiões do DS9.

Rodar no IPython: ipython --pylab, depois %run aplpy_A222-A223_image.py

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

# to start ipython --pylab


import aplpy
import numpy
import astropy

# wider field
# insert smooth
gc = aplpy.FITSFigure("A222-A223-selfcal.fits")


# Countour EVLA
rms1 = 1.67e-3
gc.show_contour(
    "A222-A223_briggs-6arcsec_subtracted.fits",
    hdu=0,
    layer=None,
    levels=[3 * rms1, 6 * rms1, 9 * rms1],
    filled=False,
    cmap=None,
    colors="blue",
    returnlevels=False,
    convention=None,
    dimensions=[0, 1],
    slices=[],
    smooth=None,
    kernel="gauss",
    overlap=False,
)


# X-Ray contours
rms2 = 20
gc.show_contour(
    "A222_XMM.fits",
    hdu=0,
    layer="list",
    levels=[3 * rms2, 6 * rms2, 9 * rms2],
    filled=False,
    cmap=None,
    colors="red",
    returnlevels=False,
    convention=None,
    dimensions=[0, 1],
    slices=[],
    smooth=None,
    kernel="gauss",
    overlap=False,
)


# DS9 regions
# gc.show_regions('peel_facets.reg')


gc.set_tick_labels_font(size="small")


gc.show_colorscale(
    vmin=-0.0024,
    vmax=0.03,
    stretch="linear",
    cmap="Greys",
    exponent=2,
    smooth=None,
    kernel="gauss",
    aspect="equal",
    interpolation="nearest",
)

# Color bar settings
gc.add_colorbar()
gc.colorbar.set_axis_label_text("Flux (Jy/beam)")


# Setscale bar
gc.add_scalebar(0.03, "1.0 Mpc", color="black")


# Insert rectangle
gc.show_rectangles(24.4166667, -12.8833333, -2.1679492, 2.1928992, color="red", linestyle="--")

# centred 24.4166667    -12.8833333


# Latex stuff
gc.set_system_latex(True)

# gc.set_theme('publication')


# gc.save('A399_Xray_overlaid_AMI.png')
