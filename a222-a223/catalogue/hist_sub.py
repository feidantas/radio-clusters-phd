# -*- coding: utf-8 -*-
"""
Histograma da imagem com fontes subtraídas

Distribuição dos pixels acima do ruído na imagem após a subtração.

Rodar dentro do CASA: casa -c hist_sub.py  (ou, no shell do CASA, exec(open('hist_sub.py').read())).

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

from __future__ import print_function  # compatível com CASA 5 (Python 2) e CASA 6 (Python 3)

import sys
import numpy as np
import pylab as pl
from conversions_fd import *

rms = float(eval(input("What is the rms? [Jy]    ")))

# In CASA
ia.open("A222-A223_briggs-6arcsec_subtracted.image")
ia.summary()
dt = ia.getregion()

# show the dimensions of the data cube
print(dt.shape)

dt1 = dt[:, :, 0, 0]
dt1.shape
n_ra = dt1.shape[0]
n_dec = dt1.shape[1]

comps = []
for i in range(0, n_ra):
    for j in range(0, n_dec):

        pixelvalue = dt1[i, j]
        if pixelvalue > 10 * rms:
            pixelpos = ia.toworld([i, j, 0, 0, 0, 0], "n")
            ra = pixelpos["numeric"][0]
            dec = pixelpos["numeric"][1]
            flux = pixelvalue
            # flux= pixelpos['numeric'][2]
            freq = pixelpos["numeric"][3]

            comps.append((i, j, ra, dec, flux, freq))


comps = np.array(comps)
n_comp = comps.shape[0]


# We can extract each of the different columns:


def plotstuff(comps):
    print(comps)
    p = comps[:, 4]
    print(p)

    # Plot cumulative distribution
    ax = pl.subplot(111)
    pl.hist(
        p,
        bins=50,
        range=[-0.5, 50],
        density=True,
        facecolor="grey",
        histtype="bar",
        alpha=0.6,
        cumulative=True,
        lw=1,
        label="A222-A223",
    )
    x_plot = np.linspace(0, 20, 1000)
    pl.xticks(fontsize=15)
    pl.xlabel("$N_{comp}$", fontsize=20)
    pl.yticks(fontsize=15)
    pl.ylabel("S [Jy]", fontsize=20)
    pl.title("A222/A223-EVLA", fontsize=20)
    pl.show()


plotstuff(comps)
