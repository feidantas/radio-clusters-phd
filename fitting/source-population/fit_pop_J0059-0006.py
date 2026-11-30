# -*- coding: utf-8 -*-
"""
População de fontes no campo J0059+0006

Compara a distribuição de fontes com a de Poisson.

Rodar com Python 3: python fit_pop_J0059-0006.py

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

import numpy as np
from scipy.stats import poisson
import pylab as pl
from scipy.optimize import curve_fit
from scipy.special import factorial


# define a function:
def fit_pop():

    # The input file should have 15 columns:
    infile = "J0059_0006.txt"

    # We will use a standard routine called "loadtxt" from the numpy library:
    # We need to skip the columns with no floating data:

    data = np.loadtxt(infile, delimiter=None, dtype=float, usecols=(16, 17))

    # We can extract each of the different columns:

    p = data[:, 0]
    q = data[:, 1]

    print(data)

    # plot poisson-deviation with no-fitted parameter

    ax = pl.subplot(111)
    pl.hist(p, bins=30, range=[-0.5, 50], density=True, color="b")
    x_plot = np.linspace(0, 20, 1000)
    pl.xlabel("S [mJy]", fontsize=20)
    pl.xticks(fontsize=15)
    pl.ylabel("$N_{sources}$", fontsize=20)
    pl.yticks(fontsize=15)
    pl.title("J0059+0006", fontsize=20)
    pl.show()

    # get poisson deviated random numbers
    data = np.random.poisson(2, 1000)

    # the bins should be of integer width, because poisson is an integer distribution
    entries, bin_edges, patches = pl.hist(p, bins=30, range=[-0.5, 50], density=True, color="g")

    # calculate binmiddles
    bin_middles = 0.5 * (bin_edges[1:] + bin_edges[:-1])

    # poisson function, parameter lamb is the fit parameter
    def poisson(k, lamb):
        return (lamb**k / factorial(k)) * np.exp(-lamb)

    # fit with curve_fit
    p1, cov_matrix = curve_fit(poisson, bin_middles, entries)

    # errors

    # menStd= np.sqrt(y)
    # width=0.05
    # pl.bar(bin_middles1,q,width=width, color='b', xerr=menStd)
    # pl.bar(bin_middles2,r,width=width, color='b', xerr=menStd)

    # plot poisson-deviation with fitted parameter
    ax = pl.subplot(111)
    pl.hist(
        p,
        bins=30,
        range=[-0.5, 50],
        histtype="bar",
        alpha=1.0,
        density=True,
        facecolor="b",
        label="J0059+0006",
    )
    x_plot = np.linspace(0, 20, 1000)
    pl.title("J0059+0006 Fitted", fontsize=20)
    pl.xlabel("S [mJy]", fontsize=20)
    pl.xticks(fontsize=15)
    pl.ylabel("$N_{sources}$", fontsize=20)
    pl.yticks(fontsize=15)
    pl.legend(loc="upper right")
    pl.plot(x_plot, poisson(x_plot, *p1), "r-", lw=2)
    pl.show()

    return


if __name__ == "__main__":
    fit_pop()
