#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Offsets de posição EVLA × NVSS

Casa as fontes dos dois catálogos e analisa as diferenças de posição.

Rodar com Python 3: python OFFSET.py

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

import sys
import numpy as np
import pylab as pl
import heapq
import math as m
from astropy.io import fits as pyfits
from scipy import integrate
from scipy.stats import poisson, norm
from scipy.optimize import curve_fit
from scipy.special import factorial
from astropy import units as u
from astropy.coordinates import SkyCoord
from astropy.coordinates import SkyOffsetFrame, ICRS
from astropy.coordinates import match_coordinates_sky
from astropy.table import Table


# define a function:
def fit_coord():

    # The input file should have 15 columns:

    # infile1="A222-A223_catlog_ascii.txt"
    infile1 = "A222-A223_briggs-13arcsec.txt"
    infile2 = "A222-A223_NVSS.txt"

    # We will use a standard routine called "loadtxt" from the numpy library:
    # RA, E_RA, DEC, E_DEC, Total_Flux, E_Total_flux

    data1 = np.loadtxt(
        infile1,
        delimiter=None,
        dtype=float,
        usecols=(
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
            8,
            9,
            10,
            11,
            12,
            13,
            14,
            15,
            16,
            17,
            18,
            19,
            20,
            21,
            22,
            23,
            24,
            25,
            26,
            27,
            28,
            29,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
            40,
            41,
            42,
            43,
        ),
    )

    # print data1

    # We can extract each of the different columns:

    Source_id = data1[:, 0]
    Isl_id = data1[:, 1]
    RA = data1[:, 2]
    E_RA = data1[:, 3]
    DEC = data1[:, 4]
    E_DEC = data1[:, 5]
    Total_flux = data1[:, 6]
    E_Total_flux = data1[:, 7]
    Peak_flux = data1[:, 8]
    E_Peak_flux = data1[:, 9]
    RA_max = data1[:, 10]
    E_RA_max = data1[:, 11]
    DEC_max = data1[:, 12]
    E_DEC_max = data1[:, 13]
    Maj = data1[:, 14]
    E_Maj = data1[:, 15]
    Min = data1[:, 16]
    E_Min = data1[:, 17]
    PA = data1[:, 18]
    E_PA = data1[:, 19]
    Maj_img_plane = data1[:, 20]
    E_Maj_img_plane = data1[:, 21]
    Min_img_plane = data1[:, 22]
    E_Min_img_plane = data1[:, 23]
    PA_img_plane = data1[:, 24]
    E_PA_img_plane = data1[:, 25]
    DC_Maj = data1[:, 26]
    E_DC_Maj = data1[:, 27]
    DC_Min = data1[:, 28]
    E_DC_Min = data1[:, 29]
    DC_PA = data1[:, 30]
    E_DC_PA = data1[:, 31]
    DC_Maj_img_plane = data1[:, 32]
    E_DC_Maj_img_plane = data1[:, 33]
    DC_Min_img_plane = data1[:, 34]
    E_DC_Min_img_plane = data1[:, 35]
    DC_PA_img_plane = data1[:, 36]
    E_DC_PA_img_plane = data1[:, 37]
    Isl_Total_flux = data1[:, 38]
    E_Isl_Total_flux = data1[:, 39]
    Isl_rms = data1[:, 40]
    Isl_mean = data1[:, 41]
    Resid_Isl_rms = data1[:, 42]
    Resid_Isl_mean = data1[:, 43]
    # S_Code = data1[:,44]

    # print "$",Source_id,"$","&","$",RA,"$","&","$",DEC,"$","&","$",Peak_flux,"\pm",E_Peak_flux,"$","&","$",Total_flux,"\pm",E_Total_flux,"$","&","$",Maj,"$","&","$",Min,"$","&","$",PA,"$","&","$",E_Maj,"$","&","$",E_Min,"$","&","$",E_PA

    # Source_id1,RA1,DEC1,Peak_flux1,E_Peak_flux1,Total_flux1,E_Total_flux1,Maj1,Min1,PA1,E_Maj1,E_Min1,E_PA1 =[],[],[],[],[],[],[],[],[],[],[],[],[]

    for i in range(len(data1)):

        Source_id1 = data1[i, 0]
        RA1 = data1[i, 2]
        DEC1 = data1[i, 4]
        Peak_flux1 = data1[i, 8] * 1000
        E_Peak_flux1 = data1[i, 9] * 1000
        Total_flux1 = data1[i, 6] * 1000
        E_Total_flux1 = data1[i, 7] * 1000
        Maj1 = data1[i, 14] * 3600
        Min1 = data1[i, 16] * 3600
        PA1 = data1[i, 18]
        E_Maj1 = data1[i, 15] * 3600
        E_Min1 = data1[i, 17] * 3600
        E_PA1 = data1[i, 19]

        # print "$",Source_id1,"$","&","$",RA1,"$","&","$",DEC1,"$","&","$",Peak_flux1,"\pm",E_Peak_flux1,"$","&","$",Total_flux1,"\pm",E_Total_flux1,"$","&","$",Maj1,"$","&","$",Min1,"$","&","$",PA1,"$","&","$",E_Maj1,"$","&","$",E_Min1,"$","&","$",E_PA1,"$"

    ####################################################################################################

    # Load NVSS tables:
    data2 = np.loadtxt(infile2, delimiter=None, dtype=float, usecols=(0, 1, 2, 10, 11, 12, 13))

    # Table is converted in degrees
    rad = data2[:, 0]  # (degrees)
    ra2 = data2[:, 1]  # degrees
    dec2 = data2[:, 2]  # degrees
    ra2_err = data2[:, 3]  # (s)
    dec2_err = data2[:, 4]  # arcsec
    S_NVSS = data2[:, 5]
    S_NVSSerr = data2[:, 6]
    # print DEC2err

    ####################################################################################################
    # DEFINE OFFSET STUFF:

    # OFFSET RA and DEC of sources in EVLA an NVSS catalogue.

    c = SkyCoord(ra=RA * u.degree, dec=DEC * u.degree)  # EVLA
    catalog = SkyCoord(ra=ra2 * u.degree, dec=dec2 * u.degree)  # NVSS
    idx, d2d, d3d = c.match_to_catalog_sky(catalog)

    print("NVSS sources", catalog)

    print("Number of sources NVSS catalog", len(catalog))

    # Different image areas may affect the RA and DEC mean values
    # We need o mask tables before the procedure:

    Dist_min = 43.8  # Initial guess for distance between sources for masking catalogs (in arcsec)
    # Let's make this initial guess as 1 beam of distance.

    # select clusters within NVSS radius:
    mask = np.where(d2d[:,] <= (Dist_min * u.arcsec))[0]  #
    member_r = d2d[mask,]
    cluster_gal = catalog[mask,]

    print("Number of sources masked:", len(mask))

    # print "Array with distances between catalogs", member_r

    # print "Sources with counterparts", cluster_gal

    """
        # Take care of nan values:

        catalog_match = cluster_gal[np.isfinite(idx)]

        print catalog_match

        #matches = catalog_match.shape[1]
        
        """

    matches = catalog[idx]  # NVSS catalog with couterparts matched

    ra_match = (matches.ra).arcsec
    dec_match = (matches.dec).arcsec

    print("Number of sources matched:", len(ra_match), len(dec_match))

    ####################################################################################################
    # EVLA and NVSS need to be in J2000 for offsetting:
    # Compute hours, min, sec from an angle in degrees.

    ra1_J2000 = c.ra  # EVLA ra

    dec1_J2000 = c.dec  # EVLA dec

    ra2_J2000 = matches.ra
    dec2_J2000 = matches.dec

    print("ra and dec EVLA - NVSS table shape:", ra1_J2000.shape, ra2_J2000.shape)

    mm1 = SkyCoord(ra1_J2000, dec1_J2000)  # EVLA
    mm2 = SkyCoord(ra2_J2000, dec2_J2000)  # NVSS

    # All sources are in arcseconds from tables
    ra_offset = (mm2.ra - mm1.ra) * np.cos(mm1.dec.to("radian"))

    # print ra_offset.to('arcsec')

    # All sources are in arcseconds from tables
    dec_offset = mm2.dec - mm1.dec

    # print dec_offset.to('arcsec')

    k_ra = ra_offset[np.where(np.sqrt(ra_offset.value**2 + dec_offset.value**2) < 0.01)]

    k_dec = dec_offset[np.where(np.sqrt(ra_offset.value**2 + dec_offset.value**2) < 0.01)]

    # print "EVLA to NVSS RA and DEC OFFSET:", (k_ra.to('arcsec'), k_dec.to('arcsec'))

    ra_offset_std = np.std(k_ra.to("arcsec"))
    dec_offset_std = np.std(k_dec.to("arcsec"))
    print("ra and dec offset standard deviation:", ra_offset_std, dec_offset_std)

    std_pos = np.array(np.sqrt((ra_offset_std) ** 2 + (dec_offset_std) ** 2))

    print("RA & DEC OFFSET standard deviation:", std_pos)

    ra_offset_mean = np.array(np.mean(k_ra.to("arcsec")))

    dec_offset_mean = np.array(np.mean(k_dec.to("arcsec")))

    print("RA & DEC OFFSET mean values:", ra_offset_mean, dec_offset_mean)

    # RA & DEC only for matched sources

    fig = pl.figure()
    ax = fig.add_subplot(111)
    ax.set_xlabel("RA [arcsec]")
    ax.set_ylabel("Dec [arcsec]")
    pl.scatter(ra_offset.to("arcsec"), dec_offset.to("arcsec"), c="r", marker="o", alpha=1.0)
    # ax.set_title("A222-A223 Radio Sources",fontsize=20)
    # \Delta RA , \Delta Dec Lines
    pl.axhline(y=dec_offset_mean, color="black", linestyle="--", zorder=1)
    pl.axvline(x=ra_offset_mean, color="black", linestyle="--", zorder=1)
    # pl.legend(loc = 'upper right')
    # set axes range
    # pl.xlim(-30, 30)
    # pl.ylim(-30, 30)
    pl.gca().set_aspect("equal", adjustable="box")
    # Plot standard deviation contours
    circ1 = pl.Circle(
        (ra_offset_mean, dec_offset_mean),
        radius=std_pos,
        color="black",
        fill=False,
        alpha=1.0,
        linewidth=2,
    )
    circ2 = pl.Circle(
        (ra_offset_mean, dec_offset_mean),
        radius=2 * std_pos,
        color="black",
        fill=False,
        alpha=1.0,
        linewidth=2,
    )
    circ3 = pl.Circle(
        (ra_offset_mean, dec_offset_mean),
        radius=3 * std_pos,
        color="black",
        fill=False,
        alpha=1.0,
        linewidth=2,
    )
    def_lim = 1.0
    pl.xlim([-30 * def_lim, 30 * def_lim + ra_offset_mean])
    pl.ylim([-30 * def_lim, 30 * def_lim + dec_offset_mean])
    ax.add_patch(circ1)
    ax.add_patch(circ2)
    ax.add_patch(circ3)
    pl.show()


if __name__ == "__main__":
    fit_coord()
