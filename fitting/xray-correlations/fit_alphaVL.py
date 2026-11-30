# -*- coding: utf-8 -*-
"""
Correlação dispersão de velocidades × luminosidade X

Ajuste de lei de potência σ_v–L_X.

Rodar com Python 3: python fit_alphaVL.py

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

# first we will import the standard libraries - these contain
# useful routines that we can use later on:
import numpy as np
import pylab as pl
import scipy.optimize as so


# define a function:
def fit_alpha():

    # The input file should have 8 columns: Cluster, redshift, V, T, Lx, v_err, t_err, l_err:
    infile = "datafile_CLUSTERS.txt"

    # We will use a standard routine called "loadtxt" from the numpy library:

    # We need to skip the first column with no floating data:
    # Skipping the first column which has the cluster's names:
    data = np.loadtxt(infile, delimiter="\t\t", dtype=str, usecols=(1, 2, 3, 4, 5, 6, 7))

    print(data)

    # This creates a single array that has all of the data in it.
    # We can view the size of the array by doing:
    print("Data array has dimensions:", data.shape)

    # We can extract each of the different columns:

    z = data[:, 0]
    V = data[:, 1]
    T = data[:, 2]
    L = data[:, 3]
    v_err = data[:, 4]
    t_err = data[:, 5]
    l_err = data[:, 6]

    # We need to set the columns for missing data:
    VL = []
    length = len(V)
    for i in range(length):
        if V[i] == "" or L[i] == "" or v_err[i] == "" or l_err[i] == "":
            pass
        else:
            VL.append([V[i], L[i], v_err[i], l_err[i]])

    VL = np.array(VL, float)
    print(VL)

    # We can then plot V-L data using the pylab library:
    pl.subplot(111)
    pl.xlabel("V$_{disp}$[Km.s$^{-1}$]")
    pl.ylabel("L$_x$ [10$^{44}$ erg.s$^{-1}$]")
    pl.scatter(VL[:, 0], VL[:, 1], c="k", marker="o")
    pl.title("Simple Plot", fontsize=20)
    pl.show()

    # or we can plot V-L with error bars:
    ax = pl.subplot(111)
    pl.xlabel("Log V$_{disp}$[Km.s$^{-1}$]")
    pl.ylabel("Log L$_x$ [10$^{44}$ erg.s$^{-1}$]")
    pl.errorbar(VL[:, 0], VL[:, 1], xerr=VL[:, 2], yerr=VL[:, 3], c="k", linestyle="")
    pl.title("Plot with errors", fontsize=20)
    ax.set_xscale("log", nonposx="clip")
    ax.set_yscale("log", nonposy="clip")

    # pl.loglog()
    pl.show()

    # We want to fit a function to these data.
    # First we need to define the function that we want to fit:
    fit_func = lambda x, a, b: a * x**b
    # To fit this function we can use many different routines from
    # the numpy or scipy libraries.
    # In this example we will use a least-squares fit.
    # We can make an initial guess at the parameters for our model:
    p0 = np.array([0.5, 0.5])
    # Now we need to call the fitting routine from the scipy library:
    p1, pcov = so.curve_fit(fit_func, VL[:, 0], VL[:, 1], p0=p0, sigma=VL[:, 3])

    print("The fitted parameters are:", p1)

    # Now we can plot them over our data for V-L:
    ax = pl.subplot(111)
    pl.xlabel("Log V$_{disp}$[Km.s$^{-1}$]")
    pl.ylabel("Log L$_x$ [10$^{44}$ erg.s$^{-1}$]")
    pl.errorbar(VL[:, 0], VL[:, 1], xerr=VL[:, 2], yerr=VL[:, 3], c="k", linestyle="")
    fitted_data = fit_func(VL[:, 0], p1[0], p1[1])
    pl.plot(VL[:, 0], fitted_data, c="b")
    pl.title("Data and Fit", fontsize=20)
    ax.set_xscale("log", nonposx="clip")
    ax.set_yscale("log", nonposy="clip")

    # pl.loglog()
    pl.show()

    return


if __name__ == "__main__":
    fit_alpha()
