#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Funções para contagens diferenciais de fontes

get_area_factor e derive_source_counts. Fragmento usado como base do diff_src_cnts.py:
algumas variáveis (intflux, bins, nsrc...) vêm do script que o chama.

Módulo / fragmento.

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

import numpy as np
import math as m
import pylab as pl
from astropy.io import fits as pyfits


def get_area_factor(zfile):
    infile = open(zfile, "r")
    flen = file_len(zfile)
    src_flux = np.zeros(flen)
    src_detpix = np.zeros(flen)
    src_area = np.zeros(flen)
    for i in range(flen):
        line = infile.readline()
        if not line:
            break
        if line.startswith("#"):
            pass
        else:
            line = line.strip()
            items = line.split()
            # Returns flux density in mJy
            src_flux[i] = float(items[0])
            src_detpix[i] = float(items[3])
            src_area[i] = float(items[4])

    infile.close()
    return src_flux, src_detpix, src_area


def derive_source_counts(flux, rms_map):
    # This is your image area, in steradians
    # For mine I calculated this as number of unblanked pixels x pixel size in arcsec,
    # then convert to sr. PyBDSM prints out the number of unblanked pixels in your image
    # when you process
    area = 23574032 * m.pi**2.0 / 180.0**2.0

    # This sets up your bins. Change this according to the range of flux densities in
    # your catalogue. In general, I'd go with a width of 0.1dex (10^0.1) and then shuffle
    # them to maintain at least 9 sources per bin. This is so you have SNR >= 3 per bin
    dexbins = (
        np.array(
            [
                0.19,
                0.223,
                0.262,
                0.308,
                0.361,
                0.424,
                0.498,
                0.585,
                0.687,
                0.807,
                0.948,
                1.279,
                1.725,
                2.327,
                3.139,
                4.234,
                5.712,
                7.705,
                12.21,
                19.35,
                30.67,
                48.61,
                77.04,
                122.1,
                193.5,
                306.7,
                1770.8,
            ]
        )
        * 1.0e-3
    )

    ## Derive image area correction factor on a *per source* basis
    # Firstly, get image sensitivity from your rms map (output this from pybdsm)
    img_sens = pyfits.getdata(rms_map)
    # This next step takes care of np.nan values
    img_sens_pix = img_sens[np.isfinite(img_sens)]
    totsize = img_sens_pix.shape[0]

    # Find number of pixels where source would be detected, where intflux
    # is the flux density of your sources
    npix = np.zeros(len(intflux))
    for z in range(nsrc):
        npix[z] = len(img_sens_pix[intflux[z] * 1.0e-3 >= 5.0 * img_sens_pix])

    # This gets your area correction factor (ACF) per source
    area_fac = npix / totsize

    # The previous steps of getting the image data and deriving the ACF can take a
    # while, so save the result so you can simply read it in again if you need to
    # re-do the process.
    np.savetxt("acf.txt", np.c_[filtered_intflux * 1.0e-3, npix, area_fac, npix, area_fac])

    catflux, catpix, catarea = get_area_factor("acf.txt")

    # Now we can derive the differential source counts. Just make sure you're
    # working with your integrated flux densities in Jy.
    counts_cor = np.zeros(len(dexbins) - 1)
    euc_cnts = np.zeros(len(dexbins) - 1)
    bin_fluxes = np.zeros(len(dexbins) - 1)

    count_bins = dexbins
    area_fac = catarea

    # Derive the differential source counts
    src_cnts = np.zeros([dexbins.size - 1, 8])
    for i in range(len(catflux)):
        k = count_bins.searchsorted(catflux[i], side="right") - 1
        # print k,catflux[i]
        src_cnts[k, 3] += 1
        src_cnts[k, 4] += 1.0 / area_fac[i]

    count_bins_width = np.zeros(len(count_bins) - 1)
    for i in range(len(count_bins_width)):
        count_bins_width[i] = count_bins[i + 1] - count_bins[i]

    # This process will output a multi-dimensional array. For each bin, you'll get
    # the following as the second index:
    #   0 - S_bottom
    #   1 - S_upper
    #   2 - S_geometric-mean
    #   3 - N_raw
    #   4 - N_area-corrected
    #   5 - dN/dS          <- differential source counts
    #   6 - dN/dS.S**2.5   <- Euclidean-normalised differential source counts
    #   7 - unc. in dN/dS.S**2.5

    for j in range(len(count_bins) - 1):
        src_cnts[j, 0] = count_bins[j]
        src_cnts[j, 1] = count_bins[j + 1]
        src_cnts[j, 2] = np.sqrt(count_bins[j] * count_bins[j + 1])
        src_cnts[j, 5] = src_cnts[j, 4] / (count_bins[j + 1] - count_bins[j]) / area
        src_cnts[j, 6] = src_cnts[j, 5] * src_cnts[j, 2] ** 2.5
        src_cnts[j, 7] = (
            np.sqrt(src_cnts[j, 4])
            / (count_bins[j + 1] - count_bins[j])
            / area
            * src_cnts[j, 2] ** 2.5
        )

    # As a last check, verify that the max ACF in a bin isn't ridiculous.
    # If it's bigger than about 10-20, may want to drop the entire bin from your
    # analysis, as the larger the ACF, the smaller area that source could be detected
    # in. This means that it could be unrepresentative of your survey region.
    for i in range(len(bins) - 1):
        inds = np.where((catflux >= bins[i]) & (catflux < bins[i + 1]))[0]
        # print 1./area_fac_eff_rms[inds]
        print("Max. ACF: {0}".format(np.max(1.0 / catarea[inds])))
