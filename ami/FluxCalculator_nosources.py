# -*- coding: utf-8 -*-
"""
Correção de feixe primário numa lista de componentes

Lê cada componente da lista (.cl), calcula a distância ao centro do apontamento e
multiplica o fluxo pela resposta do feixe primário do AMI (polinômio do AIPS).

Rodar dentro do CASA: casa -c FluxCalculator_nosources.py  (ou, no shell do CASA, exec(open('FluxCalculator_nosources.py').read())).

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

from __future__ import print_function  # compatível com CASA 5 (Python 2) e CASA 6 (Python 3)

import numpy as np

# AIPS-style primary-beam polynomial for AMI (PBPARM3..5); see the AIPS task PBCOR.
PBPARM3 = -0.0287276
PBPARM4 = 0.00358632
PBPARM5 = -0.0000182809
FREQ_GHZ = 15.0  # AMI central frequency used in the PB polynomial

ComponentList = "A1240N_2.cl"  # Change this to your component list

# Pointing centre of the cluster (J2000)
RASH, RASM, RASS = 11, 23, 32  # right ascension: h, m, s
DECSD, DECSM, DECSS = 43, 6, 30  # declination: deg, arcmin, arcsec (positive)

ra0 = np.deg2rad(RASH * 15.0 + RASM / 4.0 + RASS / 240.0)
dec0 = np.deg2rad(DECSD + DECSM / 60.0 + DECSS / 3600.0)


def primary_beam(dist_arcmin):
    """AIPS polynomial primary-beam response for a distance in arcmin from the centre."""
    X = (dist_arcmin * FREQ_GHZ) ** 2
    return 1 + X * PBPARM3 / 1e3 + X**2 * PBPARM4 / 1e7 + X**3 * PBPARM5 / 1e10


def angular_distance(ra1, dec1, ra2, dec2):
    """Great-circle distance (radians) between two positions given in radians."""
    return np.arccos(
        np.clip(
            np.sin(dec1) * np.sin(dec2) + np.cos(dec1) * np.cos(dec2) * np.cos(ra1 - ra2), -1, 1
        )
    )


# Read every component directly from the component list (the original version
# required typing the flux and position of each of the 20 sources by hand).
cl.open(ComponentList, nomodify=False)
for i in range(cl.length()):
    initial_flux = cl.getfluxvalue(i)[0]  # Stokes I [Jy]
    direction = cl.getrefdir(i)
    ra = direction["m0"]["value"]
    dec = direction["m1"]["value"]

    dist_arcmin = np.rad2deg(angular_distance(ra, dec, ra0, dec0)) * 60.0
    flux = initial_flux * primary_beam(dist_arcmin)
    print(
        "component %d: distance = %.2f arcmin, flux %.4g -> %.4g Jy"
        % (i, dist_arcmin, initial_flux, flux)
    )
    cl.setflux(i, [flux, 0.0, 0.0, 0.0])
cl.close()

print("Weeeeell...wadda ya knooooow")
