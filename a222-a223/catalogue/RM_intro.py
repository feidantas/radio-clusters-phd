#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Parâmetros da síntese de RM na banda P

Calcula resolução em Faraday, maior escala e máximo |φ| detectável para 231–471 MHz.

Rodar com Python 3: python RM_intro.py

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

import sys
import numpy as np
import pylab as pl
import scipy.optimize as so

nchan = 128.0

##############################################################################################################
# For P-Band range:

c = 3 * 1.0e8  # light speed

nu_max = 471 * 1.0e6  # Maximum frequency
nu_min = 231 * 1.0e6  # Minimum frequency


lamb_max = c / nu_min  # Maximum wavelengh

lamb_min = c / nu_max  # Minimum wavelengh

delta_nu = (nu_max - nu_min) / nchan

nu_last = nu_max - delta_nu

lam_last = c / nu_last

delta_lam_sq = np.abs(lamb_min**2 - lam_last**2)

#

sigma_lamb = 32  # channel width in wavelengh

sigma_Phi = (2 * np.sqrt(3)) / (
    lamb_max**2 - lamb_min**2
)  # Resolution: width wavelengh distribution---> FWHM of the main peak of the RMTF (Rotation Measure Transfer Function)


max_scale = np.pi / (lamb_min**2)  #


Phi_max = np.sqrt(3) / (delta_lam_sq)  # Faraday Depth absolute value


print(r"\sigma \phi:", sigma_Phi)

print("Max-scale:", max_scale)

print(r"||\Phi_{max}||:", Phi_max)


##############################################################################################################
