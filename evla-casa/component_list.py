#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Lista de componentes a partir da imagem do A222/A223

Seleciona os pixels acima de 10× o rms no modelo e cria uma lista de componentes do
CASA.

Rodar dentro do CASA: casa -c component_list.py  (ou, no shell do CASA, exec(open('component_list.py').read())).

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

from __future__ import print_function  # compatível com CASA 5 (Python 2) e CASA 6 (Python 3)

import os

import sys
import numpy as np
import pylab as pl
from conversions_fd import *

rms = float(eval(input("What is the rms? [Jy]    ")))

ia.open("A222-A223_reduced.image.tt0")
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
        if pixelvalue > 10.0 * rms:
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
    pl.hist(p, bins=50, range=[-0.5, 50], density=True, color="g", cumulative=True)
    x_plot = np.linspace(0, 20, 1000)
    pl.xticks(fontsize=15)
    pl.xlabel("$N_{comp}$", fontsize=20)
    pl.yticks(fontsize=15)
    pl.ylabel("S [Jy]", fontsize=20)
    pl.title("A222/A223-EVLA", fontsize=20)
    pl.show()


plotstuff(comps)

# -------------------------------------------------------------------
# -------COMPONENT LIST----------------------------------------------


# overwrite any existing component list file:
os.system("rm -rf A222-A223_evla_subtraction.cl")

# clear any existing component list details
# from memory:
cl.done()

# define a component - you should add one of these for each source you want to
# include:
for i in range(0, n_comp):

    # convert from radians to J2000:
    ra = rad2ra(comps[i, 2])
    if ra[0] < 10:
        ra_h = "0" + str(ra[0]) + "h"
    else:
        ra_h = str(ra[0]) + "h"

    if ra[1] < 10:
        ra_m = "0" + str(ra[1]) + "m"
    else:
        ra_m = str(ra[1]) + "m"

    if ra[2] < 10:
        ra_s = "0" + str(ra[2]) + "s"
    else:
        ra_s = str(ra[2]) + "s"

    ra_j2000 = ra_h + ra_m + ra_s

    dec = rad2dec(comps[i, 3])
    if dec[1] < 10:
        dec_d = "0" + str(dec[1]) + "d"
    else:
        dec_d = str(dec[1]) + "d"

    if dec[2] < 10:
        dec_m = "0" + str(dec[2]) + "m"
    else:
        dec_m = str(dec[2]) + "m"

    if dec[3] < 10:
        dec_s = "0" + str(dec[3]) + "s"
    else:
        dec_s = str(dec[3]) + "s"

    if dec[0] == False:
        dec_sign = "+"
    else:
        dec_sign = "-"

    dec_j2000 = dec_sign + dec_d + dec_m + dec_s

    direction = "J2000 " + ra_j2000 + " " + dec_j2000

    # add the component in to your .cl file:
    cl.addcomponent(
        dir=direction,
        flux=comps[i, 4],
        fluxunit="Jy",
        freq=str(comps[i, 5]) + "Hz",
        shape="point",
        spectrumtype="constant",
    )


# write a component list file:
cl.rename("A222-A223_evla_subtraction.cl")


# close everything down:
cl.done()
# ------------------------------------------------------------------
