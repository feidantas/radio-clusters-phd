# -*- coding: utf-8 -*-
"""
Distribuição espectral (SED) do 3C196

Versão do fit_alpha.py com gráficos formatados para a tese.

Rodar com Python 3: python fit_alpha_SED.py

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

# first we will import the standard libraries - these contain
# useful routines that we can use later on:
import numpy as np
import pylab as pl
import scipy.optimize as so


# define a function:
def fit_alpha():

    # The input file should have 3 columns: FREQ, FLUX_DENSITY, ERROR
    infile = "datafile.txt"

    # We will use a standard routine called "loadtxt" from the numpy library:
    data = np.loadtxt(infile)

    # This creates a single array that has all of the data in it.
    # We can view the size of the array by doing:
    print("Data array has dimensions:", data.shape)

    # We can extract each of the different columns:
    freq = data[:, 0]
    flux = data[:, 1]
    f_err = data[:, 2]

    # We can then plot these data using the pylab library:
    pl.subplot(111)
    pl.xlabel("Freq [Hz]", fontsize=12)
    pl.ylabel("Flux density [Jy]", fontsize=12)
    pl.scatter(freq, flux, c="r", marker="o")
    pl.title("Simple Plot", fontsize=20)
    pl.show()
    pl.loglog

    # or we can plot them with error bars:
    pl.subplot(111)
    pl.xlabel("Freq [Hz]")
    pl.ylabel("Flux density [Jy]")
    pl.errorbar(freq, flux, yerr=f_err)
    pl.title("Plot with errors", fontsize=20)
    pl.show()

    # We want to fit a function to these data.
    # First we need to define the function that we want to fit:
    fit_func = lambda x, a, b: a * (x / 1e9) ** b

    # To fit this function we can use many different routines from
    # the numpy or scipy libraries.
    # In this example we will use a least-squares fit.
    # We can make an initial guess at the parameters for our model:
    p0 = np.array([0.5, 0.5])
    # Now we need to call the fitting routine from the scipy library:
    p1, pcov = so.curve_fit(fit_func, freq, flux, p0=p0, sigma=f_err)

    print("The fitted parameters are:", p1)

    # Now we can plot them over our data:
    pl.subplot(111)
    pl.xlabel("Freq [Hz]", fontsize=12)
    pl.ylabel("Flux density [Jy]", fontsize=12)
    pl.errorbar(freq, flux, yerr=f_err, c="r")
    fitted_data = fit_func(freq, p1[0], p1[1])
    pl.plot(freq, fitted_data, c="b")
    pl.title("Data and Fit", fontsize=20)
    pl.show()

    return


if __name__ == "__main__":
    fit_alpha()
