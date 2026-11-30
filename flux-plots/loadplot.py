# -*- coding: utf-8 -*-
"""
Perfil de fluxo com ajuste gaussiano e FWHM

Rodar com Python 3: python loadplot.py

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

import numpy as np
import pylab as pl

# import matplotlib.pyplot as pl
import scipy.optimize as optimization
import math as math
from pylab import *
from matplotlib import *
from scipy.optimize import curve_fit
from matplotlib.legend_handler import HandlerLine2D


def func(x, a, b, c):
    return a + b * x + c * x * x


def gaus(x, a, b, c):
    return a * np.exp(-((x - b) ** 2) / c)


##### READS IN TEXT FILE WITH FORMAT COLUMN 1 Distance and COLUMN 2 FLUX DENSITY in JY/BE$
infile = "segtest.txt"
data = np.loadtxt(infile)
distance = data[:, 0]
flux = data[:, 1]

### Converts Flux to Jy/arcsec^2 by multiplying the flux in Jy/beam by the area of the el$
flux_convert = []
flux_convert = [i * (1 / (pi * 1.013 * 0.243) * 1000) for i in flux]

flux_jybeam = []
flux_jybeam = [i * 1.0 for i in flux]

flux_error = [i * 0.1 for i in flux]

##### Fits a Gaussian to the data and plots the gaussian ####
mean = []
signma = []

n = len(distance)
mean = sum(np.absolute(distance) * np.absolute(flux_convert)) / n
sigma = sum(np.absolute(flux_convert) * (np.absolute(distance) - mean) ** 2 / n)


popt, pcov = curve_fit(gaus, np.absolute(distance), np.absolute(flux_convert), p0=[1, mean, sigma])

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


# yerr=[((((65e-6)**2)+((0.034)**2)*(np.absolute(i))+((0.01)**2)*(i)**2)**(0.5)) for i in flux_convert]


yerr = [((55e-6) + (0.015 * np.sqrt(i)) ** 2 + (0.01 * i) ** 2) ** (0.5) for i in flux_convert]


x0 = np.array([0.0, 0.0, 0.0])
print(optimization.curve_fit(func, distance, flux_convert, x0, flux_error))


print(np.min(flux_convert), np.max(flux_convert))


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
pl.plot(np.absolute(distance), gaus(distance, *popt), "b:", label="Fit")
pl.legend(loc="upper right")
# plt.plot(p(flux_convert), '-', p30(flux_convert), '--',color='green')
pl.xlabel("Distance Across Jet Width [arcsec]")
pl.ylabel("Flux density [mJy arcsec$^{-2}$]")
# pl.scatter(distance,flux_convert,c='black',marker='o', )
# pl.title("Peak Flux Density")
pl.show()
fig.savefig("seg3.pdf", bbox_inches="tight")


raise SystemExit(0)
