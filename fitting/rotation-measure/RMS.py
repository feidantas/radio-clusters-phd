# -*- coding: utf-8 -*-
"""
Rotação de Faraday: casos 'thin' e 'thick'

Gráficos de χ × λ² para dois valores de RM.

Rodar com Python 3: python RMS.py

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
RM2 = 50.0  # rad/m^2 (valor estava em branco no original)
chi0 = np.pi  # rad

wlength = np.arange(lmin, lmax, lstep)

chi1 = RM1 * (wlength**2) + chi0
chi2 = RM2 * (wlength**2) + chi0


pl.subplot(111)
pl.title("Rotation Measure - Faraday 'thin'", fontsize=20)
pl.xlabel(r"$\lambda^2$ [m$^2$]", fontsize=12)
pl.ylabel(r"$\chi$ [rad]", fontsize=12)
pl.plot(wlength**2, chi1, c="b", label="RM < 0")
pl.legend(loc="upper left")
pl.show()

pl.subplot(111)
pl.title("Rotation Measure - Faraday 'thick'", fontsize=20)
pl.xlabel(r"$\lambda^2$ [m$^2$]", fontsize=12)
pl.ylabel(r"$\chi$ [rad]", fontsize=12)
pl.plot(wlength**2, chi2, c="b", label="RM > 0")
pl.legend(loc="upper left")
pl.show()


# --------------
