# -*- coding: utf-8 -*-
"""
Stokes Q e U para uma fonte com rotação de Faraday

Simula Q(λ²) e U(λ²) para RM = 50 rad/m² e espectro com índice −0,7.

Rodar com Python 3: python RM.py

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
lstep = 0.0001  # metres

RM = 50.0  # rad/m/m
chi0 = 0.0  # rad

wlength = np.arange(lmin, lmax, lstep)

StokesI = 1.0 * ((3e8 / wlength) / (300e6)) ** -0.7
StokesQ = StokesI * np.cos(RM * wlength**2 + chi0)
StokesU = StokesI * np.sin(RM * wlength**2 + chi0)

pl.subplot(111)
pl.title("Rotation Measure", fontsize=20)
pl.xlabel(r" $\lambda^2$ [m]", fontsize=12)
pl.ylabel("Stokes [ Q; U ]", fontsize=12)
pl.plot(wlength**2, StokesQ, c="b", label="Sotkes Q")
pl.plot(wlength**2, StokesU, c="r", label="Stokes U")

pl.legend(loc="upper left")
pl.show()


# --------------
