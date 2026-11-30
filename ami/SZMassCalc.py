# -*- coding: utf-8 -*-
"""
Massa do gás e massa total a partir do efeito SZ

Converte o fluxo SZ medido em temperatura de brilho, parâmetro de Compton y integrado,
massa do gás e massa total (assumindo fração de gás 0,12), com propagação de erros.

Rodar com Python 3: python SZMassCalc.py

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

import numpy as np
import math
from numpy import sqrt, log

flux = 3.76  # input integrated flux in millijansky
errint = 0.39  # input flux error
errrms = 0.254  # input rms error
majaxis = 4.27  # inp ut major axis of gaussian in arcmin
minaxis = 3.21  # input minor axis of gaussian in arcmin
angulardist = 1055.87  # input angular distance in Mpc
Txray = 6.7  # input x-ray temp in keV
wavelength = 1.934143  # input wavelength in cm (central freq 15.5GHz)
r200 = 2.5  # input virial radius in Mpc


k = 1.38064852 * (10**-23)  # Boltzmann constant
Tcmb = 2.725  # CMB temp
A = 1.416 * (10**-19)  # constant of normalization based on Lorentz factor


# Brightness temperature

deltaT = (((wavelength * 0.01) ** 2.0) * flux * 10.0**-29.0) / (
    2.0 * k * (1.13 * majaxis * minaxis * (1.0 / 3600.0) * (np.pi / 180.0) ** 2.0)
)  #

yparam = deltaT / (Tcmb * 2)  # Compton y-parameter

dOmega = np.pi * (r200 / angulardist) ** 2  # Solid angle

Yparam = yparam * dOmega * (angulardist) ** 2  # Integrated quantity

Mgas = Yparam / (A * Txray)  # Gas Mass

# Gass Mass error


errflux = sqrt((errint**2.0) + (errrms**2.0) + ((0.05 * flux) ** 2.0))  # Error propagation

errdeltaT = deltaT * sqrt((errflux / flux) ** 2.0)

errpercent = errdeltaT / deltaT

errMgas = errpercent * Mgas

print("The gas mass within a radius of ", r200, "Mpc is", Mgas, "+/-", errMgas, "Solar masses!")

fraction = 0.120
errfraction = 0.009

totalmass = Mgas / fraction
errtotalmass = totalmass * sqrt((errMgas / Mgas) ** 2 + (errfraction / fraction) ** 2)

print(
    "The total mass within a radius of ",
    r200,
    "Mpc is",
    totalmass,
    "+/-",
    errtotalmass,
    "Solar masses!",
)
