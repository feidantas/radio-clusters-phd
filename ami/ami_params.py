#!/usr/bin/python26
# -*- coding: utf-8 -*-
"""
Parâmetros do AMI

Feixe primário dos arranjos SA e LA, canais de frequência e parâmetros para o AIPS.

Módulo importado pelos outros scripts.

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

# Initialise AMI parameters, eg primary beam, frequencies, etc and use to primary beam correct

import sys
import numpy


def get_primary_beam(array, which_freqs, FWHM=False):
    # Best fitting sigma of primary beams for both arrays from the wiki (YCP, 19/4/12)
    # Return the sigma unless FWHM is asked for
    freqs = AMIFreqs(which_freqs)
    pb = {}
    if FWHM:
        fact = 2 * numpy.sqrt(2 * numpy.log(2))
    else:
        fact = 1
    if array == "LA":
        for c in freqs:
            pb[c] = (24.905 / float(freqs[c]) * 1e9 + 0.79) * fact
    elif array == "SA":
        for c in freqs:
            pb[c] = (101.1 / float(freqs[c]) * 1e9 + 1.89) * fact
    return pb


def get_aips_parms(array, which_freqs):
    pbparms = {}
    if array == "LA":
        if which_freqs == "DC":
            pbparms["1"] = [-0.389294, 0.658576, -0.0454918]
            pbparms["2"] = [-0.378664, 0.623101, -0.041866]
            pbparms["3"] = [-0.368463, 0.589983, -0.038573]
            pbparms["4"] = [-0.35867, 0.559036, -0.0355782]
            pbparms["5"] = [-0.349261, 0.530092, -0.0328512]
            pbparms["6"] = [-0.340218, 0.502997, -0.0303649]
            pbparms["7"] = [-0.331522, 0.477611, -0.0280954]
            pbparms["8"] = [-0.323154, 0.453807, -0.0260214]
            pbparms["a"] = [-3.53918e-01, 5.44324e-01, -3.41829e-02]
    elif array == "SA":
        if which_freqs == "DC":
            pbparms["1"] = [-3.06397e-02, 4.07963e-03, -2.21797e-05]
            pbparms["2"] = [-3.00744e-02, 3.93046e-03, -2.09744e-05]
            pbparms["3"] = [-2.95245e-02, 3.78805e-03, -1.98449e-05]
            pbparms["4"] = [-2.89896e-02, 3.65204e-03, -1.87857e-05]
            pbparms["5"] = [-2.84691e-02, 3.52207e-03, -1.77918e-05]
            pbparms["6"] = [-2.79625e-02, 3.39783e-03, -1.68588e-05]
            pbparms["7"] = [-2.74693e-02, 3.27902e-03, -1.59824e-05]
            pbparms["8"] = [-2.69890e-02, 3.16537e-03, -1.51586e-05]
            pbparms["a"] = [-2.87276e-02, 3.58632e-03, -1.82809e-05]
    else:
        print("Unknown array")
        sys.exit(1)
    return pbparms


def AMIFreqs(which_freqs, bin=False):
    """Define AMI telescope parameters"""
    # Define dictionary of AMI frequency channels (RF channel, \nu/Hz)
    if which_freqs == "DC":
        if not bin:
            bin = 8
        rfreq = 13.0e9  # Reference RF (Hz)
        dfreq = 5.0e9  # Bandwidth (Hz)
        dchan1 = dfreq / bin
        freqs = numpy.arange(bin) * dchan1 + (rfreq + dchan1 / 2.0)
        frequencies = {}
        for i in range(bin):
            frequencies[str(i + 1)] = str(freqs[i])
        frequencies["a"] = str(15.5e9)
    else:
        print("Frequencies not recognised, quitting")
        sys.exit(1)
    return frequencies
