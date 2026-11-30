# -*- coding: utf-8 -*-
"""
Densidade do gás a partir do parâmetro y (SZ)

Estima a densidade do gás intra-aglomerado e a extensão em que ela supera 100× a
densidade crítica, a partir do parâmetro y e da temperatura em raio-X (exemplo: A399).

Rodar com Python 3: python density.py

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

import numpy as np
import math
from numpy import sqrt, log

# For A399

y = 3.5544 * (10**-5)  # input y-parameter
Txray = 7230  # input x-ray temp in eV
rhocrit = 9.8278 * (10**-30)  # input critical density of universe at cluster (g cm-3)
FWHM = 330  # input average size of SZ region in arcsecs (2xAMI-LA PB)
z = 0.0718  # input redshift of cluster

k = 1.38064852 * (10**-23)  # Boltzmann constant
eV = 1.602176565 * (10**-19)  # Electron Volt
me = 9.10938356 * (10**-31)  # Rest mass of electron
c = 299792458  # Speed of light

sigmaT = 6.6524587158 * (10**-29)  # Thomson cross-section
mue = 1.14  # mean mass per particle in terms of an electron mass
mp = 1.67 * (10**-27)  # Rest mass of proton


Txk = (Txray * eV) / k  # X-Ray Tamperature energy

N = (k * Txk) / (me * (c**2))  # First paramenter to be multiplied by N

M = 1 / (mue * mp)  # Maxwellian Plasma factor

dist = (z * c) / 70000  # distance

dl = (FWHM / 3600) * np.pi * 1 / 180 * dist * 3.0857 * (10**22)  # beam l.o.s. increment

rhogdl = y / (N * sigmaT * M)  # Cluster density per beam

rhog = rhogdl / dl * (10**-3)  # Cluster density g cm-3

print("The density of this galaxy cluster in grams per cubic centimetre is")
print(rhog)

ratio = rhog / rhocrit  # Cluster critical density factor

d = -log(100.0000000000000 / ratio)

sigma = FWHM / (2 * sqrt(2 * log(2)))

x = sqrt(d * 2 * (sigma**2))

xdist = x * dist

r_200 = (xdist / 3600) * (np.pi) * 1 / 180

print(" ")
print("The radius of this galaxy cluster to r_200 in Mpc is")
print(r_200)
