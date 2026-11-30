#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Potência rádio × propriedades em raio-X

Calcula a potência rádio das fontes e compara com luminosidade e temperatura em raio-X
(XMM).

Rodar com Python 3: python radio_power.py

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

import sys
import numpy as np

import pylab as pl
import scipy.optimize as so
from scipy.optimize import curve_fit
import scipy.integrate as integrate
from astropy.io import fits as pyfits
from astropy import units as u
from astropy.coordinates import SkyCoord
from astropy.coordinates import SkyOffsetFrame, ICRS
from astropy.coordinates import match_coordinates_sky
from astropy.table import Table

# The input file should have 15 columns:

infile1 = "A222_A223-flux_density.txt"


# We will use a standard routine called "loadtxt" from the numpy library:
# RA, E_RA, DEC, E_DEC, Total_Flux, E_Total_flux
data1 = np.loadtxt(
    infile1,
    delimiter=None,
    dtype=float,
    usecols=(
        9,
        10,
    ),
)


# We can extract each of the different columns:

ST = data1[:, 0]  # Total_Flux
ST_e = data1[:, 1]  # E_Total_Flux real


# Radio power
alpha = 1.3  # Spectral index of diffuse radio sources
D_L = 3.21 * 10 ** (25)  # Luminosity distance (m)
z = 0.21  # redshift
cat_int_flux = ST  # integrated flux from EVLA catalog (Jy)
cat_int_flux_err = ST_e


P_368 = 4 * np.pi * ((D_L) ** 2) * cat_int_flux * (1 + z) ** (1 - alpha)  # Radio Power (W Hz^{-1})

P_368_err = (
    4 * np.pi * ((D_L) ** 2) * cat_int_flux_err * (1 + z) ** (1 - alpha)
)  # Radio Power error (W Hz^{-1})

# print P_368


# X-Ray data

# From ROSAT (A222-A223 only)
# infile2="A222-A223_Xray.txt"


# From XMM (A222-A223 wide field)
infile3 = "A222-A223_XMM.txt"

data3 = np.loadtxt(infile3, delimiter=None, dtype=float, usecols=(0, 1, 2, 3))
# We can extract each of the different columns:

ra1x = data3[:, 0]  # degrees

dec1x = data3[:, 1]  # degrees

STx = data3[:, 2]  # Total_Flux (mW m^{-2})
ST_ex = data3[:, 3]  # E_Total_Flux


# print STx


# X-ray Luminosity

cat_Xray_flux = STx * 10 ** (10)  # Flux 10^{3} mW * 10^{7} ---> (erg s^{-1})
cat_Xray_flux_err = ST_ex * 10 ** (10)

L_X = 4 * np.pi * ((D_L) ** 2) * cat_Xray_flux  # Luminosity erg s^{-1}
L_X_err = 4 * np.pi * ((D_L) ** 2) * cat_Xray_flux_err  # Luminosity error erg s^{-1}


# We need to set the columns for missing data:
P_368L_X = []
length = len(L_X)
for i in range(length):
    if P_368[i] == "" or L_X[i] == "" or P_368_err[i] == "" or L_X_err[i] == "":
        pass
    else:
        P_368L_X.append([P_368[i], L_X[i], P_368_err[i], L_X_err[i]])

P_368L_X = np.array(P_368L_X, float)
print(P_368L_X)


# Extracting only data for 2-Dimensions T-Lx:
pl.subplot(111)
pl.ylabel("$P_{368}$ [W.Hz$^{-1}$]")
pl.xlabel("L$_X$ [10$^{44}$ erg.s$^{-1}$]")
pl.scatter(P_368L_X[:, 0], P_368L_X[:, 1], c="r", marker="o")
pl.title("Simple Plot", fontsize=20)
# pl.loglog
pl.show()


# or we can plot T-Lx with error bars:
ax = pl.subplot(111)
pl.ylabel("$P_{368}$ [W.Hz$^{-1}$]")
pl.xlabel("L$_X$ [10$^{44}$ erg.s$^{-1}$]")
pl.errorbar(
    P_368L_X[:, 0], P_368L_X[:, 1], xerr=P_368L_X[:, 2], yerr=P_368L_X[:, 3], c="r", linestyle=""
)
pl.title("Plot with errors", fontsize=20)
pl.loglog()
pl.show()


# We want to fit a function to these data.
# First we need to define the function that we want to fit
fit_func1 = lambda x, a, b: a * (x) ** b


# To fit this function we can use many different routines from
# the numpy or scipy libraries.
# In this example we will use a least-squares fit.
# We can make an initial guess at the parameters for our model:
p0 = np.array([0.5, 0.5])
# popt=np.array([10**(-3),10**(0)])
# Now we need to call the fitting routine from the scipy library:
p1, pcov = so.curve_fit(fit_func1, P_368L_X[:, 0], P_368L_X[:, 1], p0=p0, sigma=P_368L_X[:, 3])


print("The fitted parameters are:", p1)


# Now we can plot them over our data log-log with errors:
ax = pl.subplot(111)
pl.ylabel(r"P$_{368 \mathrm{MHz}}$ [W.Hz$^{-1}$]")
pl.xlabel("L$_X$ [10$^{44}$ erg.s$^{-1}$]")
pl.errorbar(
    P_368L_X[:, 0], P_368L_X[:, 1], xerr=P_368L_X[:, 2], yerr=P_368L_X[:, 3], c="r", linestyle=""
)
pl.scatter(P_368L_X[:, 0], P_368L_X[:, 1], c="r", marker="o")
# S_fit = 10**np.linspace(-3,0,5000)
# fitted_data = fit_func1(P_368L_X[:,0],p1[0],p1[1])
# pl.plot(fitted_data, c='black', linestyle='--')
# pl.xlim(1e-3,1)
# pl.ylim(1e3,1e9)
pl.loglog()
pl.show()
