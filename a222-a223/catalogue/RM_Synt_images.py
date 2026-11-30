# -*- coding: utf-8 -*-
"""
Preparação dos cubos para a síntese de RM

Gera imagens por canal nos parâmetros de Stokes I, Q, U, V e exporta para FITS. Também
calcula a resolução em profundidade de Faraday e a maior escala detectável na banda P.

Rodar dentro do CASA: casa -c RM_Synt_images.py  (ou, no shell do CASA, exec(open('RM_Synt_images.py').read())).

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

from __future__ import print_function  # compatível com CASA 5 (Python 2) e CASA 6 (Python 3)

import numpy as np
import pylab as pl
import sys, os
import scipy.optimize as so

# For P-band range:

nchan = 128  # Number o channels ( can be switched for average of channels)
c = 3 * 1.0e8  # light speed

nu_max = 471 * 1.0e6  # Maximum frequency
nu_min = 231 * 1.0e6  # Minimum frequency

lamb_max = c / nu_min  # Maximum wavelengh
lamb_min = c / nu_max  # Minimum wavelengh

delta_nu = (nu_max - nu_min) / nchan

nu_last = nu_max - delta_nu
lamb_last = c / nu_last
delta_lam_sq = np.abs(lamb_min**2 - lamb_last**2)


sigma_lamb = 32  # channel width in wavelengh

sigma_Phi = (2 * np.sqrt(3)) / (
    lamb_max**2 - lamb_min**2
)  # Resolution : width wavelengh distribution ---> FWHM of the main peak of the RMTF ( Rotation Measure Transfer Function)


max_scale = np.pi / (lamb_min**2)  #


# Sigma_Phi and max_scale alow resolving Faraday Thick structures


Phi_max = np.sqrt(3) / (delta_lam_sq)  # Faraday Depth absolut value

print(r"\sigma \phi:", sigma_Phi, "Resolution : width wavelengh distribution")

print(
    "Max-scale:", max_scale, " Together with sigma_Phi, allow to resolve Faraday Thick Structures"
)

print(r"||\Phi_{max}||:", Phi_max, "Faraday Depth absolute value")


##########################################################################


splitms1 = "14B-248-CALIB_TARGET.MS"

refantenna = "ea28"


# Make image of all channels in IQUV casa image.
# uvtaper? (specify target resolution)

for i in range(0, 15):

    spectral_win = i

    for j in range(0, 127):

        ch = j

        filename1 = "IQUV_A222-A223_spw_" + str(i).zfill(2) + "_ch" + str(j).zfill(3)

        spw_ch = str(i) + ":" + str(j)

        # pick only the images files
        filename2 = "IQUV_A222-A223_spw_" + str(i).zfill(2) + "_ch" + str(j).zfill(3) + ".MS.image"

        # Stokes Parameters split process;

        filename_I = "A222-A223_spw_" + str(i).zfill(2) + "_ch" + str(j).zfill(3) + "__I"

        filename_Q = "A222-A223_spw_" + str(i).zfill(2) + "_ch" + str(j).zfill(3) + "__Q"

        filename_U = "A222-A223_spw_" + str(i).zfill(2) + "_ch" + str(j).zfill(3) + "__U"

        filename_V = "A222-A223_spw_" + str(i).zfill(2) + "_ch" + str(j).zfill(3) + "__V"

        FITSname_I = "A222-A223_spw_" + str(i).zfill(2) + "_ch" + str(j).zfill(3) + "__I.fits"

        FITSname_Q = "A222-A223_spw_" + str(i).zfill(2) + "_ch" + str(j).zfill(3) + "__Q.fits"

        FITSname_U = "A222-A223_spw_" + str(i).zfill(2) + "_ch" + str(j).zfill(3) + "__U.fits"

        FITSname_V = "A222-A223_spw_" + str(i).zfill(2) + "_ch" + str(j).zfill(3) + "__V.fits"

        # No mask
        # No nterms
        # psfmode set as "clarkstokes"

        clean(
            vis=splitms1,
            imagename=filename1,
            field="0",
            spw=spw_ch,
            phasecenter=[""],
            imsize=2048,
            niter=500,
            gridmode="",
            psfmode="clarkstokes",
            imagermode="csclean",
            mask=[""],
            threshold="0.8mJy",
            wprojplanes=256,
            cell=["20arcsec"],
            stokes="IQUV",
            multiscale=[0, 3, 6, 9],
            weighting="briggs",
            robust=-0.0,
        )

        # remove any extra existing PSF, FLUX, RESIDUAL extensions:

        os.system("rm -rf *.residual *.flux *.psf")

        # Split out I,Q U and V :

        immath(imagename=filename2, outfile=filename_I, expr="IM0", stokes="I")

        immath(imagename=filename2, outfile=filename_Q, expr="IM0", stokes="Q")

        immath(imagename=filename2, outfile=filename_U, expr="IM0", stokes="U")

        immath(imagename=filename2, outfile=filename_V, expr="IM0", stokes="V")

        # Convert Q & U casa images to FITS files using "casa exportfits"

        exportfits(imagename=filename_I, fitsimage=FITSname_I)

        exportfits(imagename=filename_Q, fitsimage=FITSname_Q)

        exportfits(imagename=filename_U, fitsimage=FITSname_U)

        exportfits(imagename=filename_V, fitsimage=FITSname_V)


### Using Kvis  ######################################################
######################################################################
# Analyze using Kvis in Q and U, the bad channels (RFI) and get rid of them.

# Kvis *spw_00*U*
# or
# Kvis *spw_00*Q*
# 	view
# 		freeze
# 			ctrl I
# 			S
######################################################################
