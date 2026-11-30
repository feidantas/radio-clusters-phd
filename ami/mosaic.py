# -*- coding: utf-8 -*-
"""
Parâmetros de imageamento de mosaicos

Calcula o centro e o tamanho de um mosaico a partir da tabela FIELD do measurement set
(tratando a passagem de RA por 0h) para definir o clean.

Rodar dentro do CASA: casa -c mosaic.py  (ou, no shell do CASA, exec(open('mosaic.py').read())).

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

from __future__ import print_function  # compatível com CASA 5 (Python 2) e CASA 6 (Python 3)

import numpy as np
import matplotlib.pyplot as plt
import os, sys

exec(compile(open("mytasks.py", "rb").read(), "mytasks.py", "exec"))


def mosaic_pars(vis):
    tb.open(vis + "/FIELD")
    codes = tb.getcol("CODE")
    pos = np.squeeze(tb.getcol("REFERENCE_DIR"))
    tb.close()
    I = np.nonzero(codes == "C")[0]
    pos[:, I] = np.nan
    # Find the max difference and centre in RA given that the angles (in radians) may wrap around 0
    pos[0, pos[0, :] < 0.0] += 2 * np.pi
    pos[0, pos[0, :] >= 2 * np.pi] -= 2 * np.pi
    alpha = np.sort(pos[0, :])
    alpha = alpha[~np.isnan(alpha)]
    alpha2 = np.r_[alpha[1:], alpha[0]]
    circdiff = np.arctan2(np.sin(alpha2 - alpha), np.cos(alpha2 - alpha))
    maxpos = np.nanargmax(np.abs(circdiff))
    RA_sep = np.abs(circdiff[maxpos])
    # This is the right way round whether wrapping or not (I think...)
    min_RA = alpha2[maxpos]
    max_RA = alpha[maxpos]
    RA_cen = min_RA + RA_sep / 2.0
    if RA_cen >= 2 * np.pi:
        RA_cen -= 2 * np.pi
    if RA_cen < 0:
        RA_cen += 2 * np.pi
    # Now find min dec and max distance
    min_dec = np.nanmin(pos[1, :])
    max_dec = np.nanmax(pos[1, :])
    dec_sep = max_dec - min_dec
    dec_cen = min_dec + dec_sep / 2.0
    # Find max RA sep on the sky
    RA_sep *= max(np.cos(min_dec), np.cos(max_dec))
    maxsep = max(RA_sep, dec_sep)
    # Get maximum beam size
    pbpars = vp.getvp("AMI-" + ami_arr)
    pbmax = qa.convert(pbpars["maxrad"], "rad")["value"]  # radians
    reffreq = qa.convert(pbpars["reffreq"], "Hz")["value"]
    pbmax *= reffreq / 13.0e9
    maxsep += (
        pbmax * 2.2
    )  # 1x maxrad on either side of the outer pointings, plus a bit extra for padding
    # Format the angles
    RA_cen = qa.time(qa.quantity(RA_cen, "rad"), prec=8)[0]
    dec_cen = qa.angle(qa.quantity(dec_cen, "rad"), prec=7, form="dig2")[0]
    return RA_cen, dec_cen, maxsep


ami_arr = "LA"
target = "0217+70E"

RA, dec, minsize = mosaic_pars(target + ".ms")
myphasecenter = "J2000 " + RA + " " + dec
clean(
    vis=target + ".ms",
    imagename=target + "_clean1",
    field="",
    spw="",
    niter=5000,
    imsize=480,
    cell="6arcsec",
    interactive=False,
    weighting="natural",
    threshold="0.0001mJy",
    imagermode="mosaic",
    ftmachine="ft",
    phasecenter=myphasecenter,
    minpb=0.1,
)
