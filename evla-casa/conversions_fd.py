# -*- coding: utf-8 -*-
"""
Conversões de coordenadas

Radianos ↔ graus, e para horas/min/seg (RA) e graus/arcmin/arcsec (Dec). Funções
equivalentes às do script casapy2bbs.py do LOFAR.

Módulo importado pelos outros scripts.

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

import numpy as np


# --------------------------------------------------------
# Return the fractional part of the floating point number x.
def fraction(x):
    return np.modf(x)[0]


# Convert an angle from degrees to radians.
def deg2rad(angle):
    return (angle * np.pi) / 180.0


# Convert an angle from radians to degrees.
def rad2deg(angle):
    return (angle * 180.0) / np.pi


# --------------------------------------------------------
# Compute hours, min, sec from an angle in radians.
def rad2ra(angle):
    deg = np.fmod(rad2deg(angle), 360.0)
    if deg < 0.0:
        deg += 360.0
    # Ensure positive output (deg could equal -0.0).
    deg = abs(deg)
    assert deg < 360.0

    return (int(deg / 15.0), int(fraction(deg / 15.0) * 60.0), fraction(deg * 4.0) * 60.0)


# --------------------------------------------------------
# Compute degrees, arcmin, arcsec from an angle in radians, in the range [-90.0, +90.0].
def rad2dec(angle):
    deg = np.fmod(rad2deg(angle), 360.0)
    if deg > 180.0:
        deg -= 360.0
    elif deg < -180.0:
        deg += 360.0

    sign = deg < 0.0
    deg = abs(deg)
    assert deg <= 90.0

    return (sign, int(deg), int(fraction(deg) * 60.0), fraction(deg * 60.0) * 60.0)


# --------------------------------------------------------
# --------------------------------------------------------
