# -*- coding: utf-8 -*-
"""
Perfil de fluxo ao longo de um segmento

Converte Jy/feixe em Jy/arcsec² e ajusta uma gaussiana ao perfil.

Rodar com Python 3: python flux_plot2.py

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

import numpy as np
import pylab as pl

# import matplotlib.pyplot as pl
import scipy.optimize as so
import math as math
from pylab import *
from matplotlib import *
from scipy.optimize import curve_fit
from matplotlib.legend_handler import HandlerLine2D

##### READS IN TEXT FILE WITH FORMAT COLUMN 1 Distance and COLUMN 2 FLUX DENSITY in JY/BEAM #########
infile = "seg1a.txt"
data = np.loadtxt(infile)
distance = data[:, 0]
flux = data[:, 1]

### Converts Flux to Jy/arcsec^2 by multiplying the flux in Jy/beam by the area of the elliptical beam ##
flux_convert = []
flux_convert = [i * (1 / (pi * 0.29 * 0.16)) for i in flux]

flux_jybeam = []
flux_jybeam = [i * 1.0 for i in flux]


###converts error but I commented out because not needed for first plot
# flux_error=[]
# flux_convert_error=[]
# flux_error=[i*0.05 for i in flux]
# flux_convert_error=[i*(1/(pi*0.29*0.16)) for i in flux_error]


### FIRST PLOT NOT OVERLY IMPORTANT.  Just plots the flux density (Jy/arcsec^2) vs distance
fig = pl.figure()
pl.subplot(111)
pl.xlabel("Distance Across Jet Width [arcsec]")
pl.ylabel("Flux density [Jy $arcsec^{-2}$]")
pl.scatter(distance, flux_convert, c="black", marker="o")
pl.title("Peak Flux Density")
pl.show()


##### Fits a Gaussian to the data and plots the gaussian ####
mean = []
signma = []

n = len(distance)
mean = sum(np.absolute(distance) * np.absolute(flux_convert)) / n
sigma = sum(np.absolute(flux_convert) * (np.absolute(distance) - mean) ** 2 / n)


def gaus(distance, a, distance_0, sigma):
    return a * exp(-((distance - distance_0) ** 2) / (2 * sigma**2))


popt, pcov = curve_fit(
    gaus, np.absolute(distance), np.absolute(flux_convert), p0=[500, mean, sigma]
)


##Plots gaussian function to test plot
pl.plot(np.absolute(distance), gaus(distance, *popt), "b:", label="fit")
pl.legend()
pl.title("FWHM")
pl.xlabel("Distance [arcsec]")
pl.ylabel("FWHM [ Jy $arcsec^{-2}$]")
pl.show()

FWHM = []
FWHM = 2 * np.sqrt(np.log(2)) * sigma


## Prints FWHM, and lengths of arrays to ensure they are all the same. They should be! Only needed this for debugging purposes. Can # remove
print(FWHM)
print(len(flux))
print(len(flux_convert))
print(len(distance))


##  From Paddy's 1995 paper we used the error is sigma=(n^2+a^2*I+b^2*I^2)^(0.5) but had to use absolute value for I in the first
##  part due to negative vales from image

yerr = [
    ((((65e-6) ** 2) + ((0.01304) ** 2) * (np.absolute(i)) + ((-0.0135) ** 2) * (i) ** 2) ** (0.5))
    for i in flux_convert
]

yerr_jyb = [
    ((((65e-6) ** 2) + ((0.01304) ** 2) * (np.absolute(i)) + ((-0.0135) ** 2) * (i) ** 2) ** (0.5))
    for i in flux_jybeam
]


## Plot of Flux density vs distance with error bars.

fig = pl.figure()
pl.errorbar(
    distance,
    flux_convert,
    yerr=yerr,
    fmt="-o",
    color="black",
    markersize=2,
    ecolor="red",
    capsize=2,
)
pl.errorbar(distance, flux_convert, c="black", fmt="-o", markersize=1, label="Data")
pl.legend(loc="upper right")
pl.subplot(111)
pl.plot(np.absolute(distance), gaus(distance, *popt), "b:", label="fit")
pl.legend(loc="upper right")
# plt.plot(p(flux_convert), '-', p30(flux_convert), '--',color='green')
pl.xlabel("Distance Across Jet Width [arcsec]")
pl.ylabel("Flux density [Jy $arcsec^{-2}$]")
# pl.scatter(distance,flux_convert,c='black',marker='o', )
pl.title("Peak Flux Density")
pl.show()
