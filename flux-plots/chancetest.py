# -*- coding: utf-8 -*-
"""
Teste de ajuste gaussiano num perfil de fluxo

Rodar com Python 3: python chancetest.py

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

import numpy as np
from matplotlib import *
import matplotlib.pyplot as plt
import pylab
from scipy.optimize import curve_fit

infile = "segtest.txt"
data = np.loadtxt(infile)
distance = data[:, 0]
# distance_peak = max(range(len(flux)), key = lambda x: flux[x])

flux = data[:, 1]

n = len(distance)
mean = np.mean(flux)
sigma = np.std(flux)
peak = np.max(flux)
distace_peak = max(list(range(len(flux))), key=lambda x: flux[x])


def gaus(x, a, m, s):
    return a * np.exp(-((x - m) ** 2) / (2 * s**2))


popt, pcov = curve_fit(gaus, distance, flux, p0=[np.max(flux), mean, sigma])


distance_peak = max(list(range(len(flux))), key=lambda x: flux[x])
dist_array = np.linspace(np.min(distance), np.max(distance), num=500)
gaus_plot = gaus(dist_array, *popt)
dist_array -= distance[distance_peak]
distance -= distance[distance_peak]


fig = plt.figure()
plt.plot(distance * 100, flux, "b+:", linewidth=2, markersize=10, label="Data")
plt.plot(
    dist_array * 100,
    gaus_plot,
    color="black",
    marker="o",
    linestyle="dashed",
    linewidth=2,
    markersize=1,
    label="Fit",
)
plt.xlabel("Distance from core [mas]")
plt.ylabel("Surface brightness [mJy/Beam]")
plt.legend()
plt.show()
fig.savefig("segtest.pdf", bbox_inches="tight")
