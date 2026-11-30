# -*- coding: utf-8 -*-
"""
Imagem do A222/A223 com APLpy e redshifts

Imagem ótica com contornos EVLA e XMM e as galáxias marcadas por faixa de redshift.

Rodar no IPython: ipython --pylab, depois %run aplpy_image.py

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

import numpy as np

# to start ipython --pylab


import aplpy
import numpy

# wider field
gc = aplpy.FITSFigure("A222-A223_DSS_LargeField.fits")

# reduced field
# gc = aplpy.FITSFigure('A222-A223_DSS_reducedTarget.fits')
gc.set_tick_labels_font(size="small")

gc.show_colorscale(
    cmap="gist_heat",
    stretch="linear",
    exponent=2,
    smooth=None,
    kernel="gauss",
    aspect="equal",
    interpolation="nearest",
)

gc.add_colorbar()

# Countour EVLA
rms = 1.4e-3
gc.show_contour(
    "A222-A223-selfcal.fits",
    hdu=0,
    layer=None,
    levels=[3 * rms, 5 * rms, 10 * rms],
    filled=False,
    cmap=None,
    colors="white",
    returnlevels=False,
    convention=None,
    dimensions=[0, 1],
    slices=[],
    smooth=None,
    kernel="gauss",
    overlap=False,
)

# Countour XMM
rms2 = 16.64
gc.show_contour(
    "A222_XMM.fits",
    hdu=0,
    layer=None,
    levels=[3 * rms2, 5 * rms2, 10 * rms2],
    filled=False,
    cmap=None,
    colors="yellow",
    returnlevels=False,
    convention=None,
    dimensions=[0, 1],
    slices=[],
    smooth=None,
    kernel="gauss",
    overlap=False,
)

# Countour NVSS
rms2 = 3.64e-4
gc.show_contour(
    "A222_NVSS.fits",
    hdu=0,
    layer=None,
    levels=[3 * rms2, 5 * rms2, 10 * rms2],
    filled=False,
    cmap=None,
    colors="Blue",
    returnlevels=False,
    convention=None,
    dimensions=[0, 1],
    slices=[],
    smooth=None,
    kernel="gauss",
    overlap=False,
)

gc.add_scalebar(0.03, "1.0 Mpc", color="white")

# gc.show_rgb('DSS_colored.jpg')


# Vizier catlog
data1 = np.genfromtxt(
    "A222-A223_REDSHIFT-1.txt", delimiter=None, dtype=np.float64, usecols=(1, 2, 9)
)

# A222-A223 - only
data2 = np.genfromtxt(
    "A222-A223_REDSHIFT-2.txt", delimiter=None, dtype=np.float64, usecols=(0, 1, 11)
)

# NED tables
data3 = np.genfromtxt(
    "A222-A223_REDSHIFT-3.txt", delimiter=None, dtype=np.float64, usecols=(3, 4, 6)
)
# rshift = np.array([float(f) for f in data[:,2]])


ra1 = data1[:, 0]
dec1 = data1[:, 1]
z1 = data1[:, 2]

# A222-A223 system only
ra2 = data2[:, 0]
dec2 = data2[:, 1]
z2 = data2[:, 2]

# data3
ra3 = data3[:, 0]
dec3 = data3[:, 1]
z3 = data3[:, 2]

gc.show_markers(ra1, dec1, edgecolor="red", facecolor="none", marker="o", s=100, alpha=1.0)
gc.show_markers(ra2, dec2, edgecolor="green", facecolor="none", marker="o", s=100, alpha=1.0)
gc.show_markers(ra3, dec3, edgecolor="pink", facecolor="none", marker="o", s=100, alpha=1.0)


# gc.save('tutorial.png')
