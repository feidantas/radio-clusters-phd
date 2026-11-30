# -*- coding: utf-8 -*-
"""
Ângulo de polarização × λ² para duas profundidades de Faraday

Ilustra χ = χ₀ + RM·λ² na banda P para RM negativo e positivo.

Rodar com Python 3: python FD.py

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

import numpy as np
from scipy.optimize import leastsq
import pylab as pl

# -------------

fmin = 230e6  # Hz
fmax = 470e6
lmin = 3e8 / fmax  # metres
lmax = 3e8 / fmin
lstep = 0.01  # metres

RM1 = -50.0  # rad/m/m
chi01 = 30 * np.pi  # rad

RM2 = 50.0  # rad/m/m
chi02 = np.pi  # rad

wlength = np.arange(lmin, lmax, lstep)

chi1 = RM1 * (wlength**2) + chi01
chi2 = RM2 * (wlength**2) + chi02


pl.subplot(111)
pl.title(r"Rotation Measure - $n-\pi$ ambiguity", fontsize=20)
pl.xlabel(r" $\lambda^2$ [m]", fontsize=12)
pl.ylabel(r"$\chi$ [rad]", fontsize=12)
pl.plot(wlength**2, chi1, c="b", label="RM < 0")
pl.plot(wlength**2, chi2, c="g", label="RM > 0")
pl.legend(loc="upper left")
pl.show()


# --------------
