# -*- coding: utf-8 -*-
"""
Self-cal e imageamento campo a campo para o AMI-LA

Percorre os apontamentos (campos) de um mosaico do AMI-LA, aplicando self-cal e clean em
cada um.

Rodar dentro do CASA: casa -c LA_selfcal-clean-fields.py  (ou, no shell do CASA, exec(open('LA_selfcal-clean-fields.py').read())).

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

from __future__ import print_function  # compatível com CASA 5 (Python 2) e CASA 6 (Python 3)

import numpy as np
import pylab as pl
import sys, os
import scipy.optimize as so

splitms1 = "A569_flag.ms"

refantenna = "1"

phasecnt = "J2000 07h09m07.784 +48d36m58.314"


#
for i in range(0, 1):

    image_in = i

    for j in range(0, 61):

        fld = str(j)

        # print fld

        filename0 = "A569-clean_im_field-" + str(j).zfill(2)

        # print filename0

        # spw_ch = str(i)+":"+str(j);

        # Selfcal images
        filename1 = "A569-SC1_im_field-" + str(j).zfill(2)
        filename2 = "A569-SC2_im_field-" + str(j).zfill(2)
        # print filename1
        # print filename2

        # Caltables

        caltab1 = "SC1_" + str(j) + ".Gp"
        caltab2 = "SC2_" + str(j) + ".Gp"

        # print caltab1
        # print caltab2

        clearcal(vis=splitms1)

        print("Cleaning the 1st model for SELFCAL")
        clean(
            vis=splitms1,
            imagename=filename0,
            field=fld,
            spw="",
            smallscalebias=0.6,
            interactive=False,
            mask=["A569-clean_im_LA2.mask"],
            imsize=512,
            cell="4.5arcsec",
            phasecenter=phasecnt,
            stokes="I",
            weighting="natural",
            robust=0.0,
            uvtaper=False,
            outertaper=[""],
            innertaper=["1.0"],
            niter=100,
            threshold="3.0mJy",
            npercycle=100,
            nterms=2,
            usescratch=True,
        )

        print("1st Selfcal Cycle >>>>>>>>")
        print(" >>>>gaintable solutions (selfcal1.Gp)")
        gaincal(
            vis=splitms1,
            caltable=caltab1,
            field=fld,
            spw="",
            solint="120s",
            minsnr=3.0,
            selectdata=True,
            gaintype="G",
            calmode="p",
            refant=refantenna,
            solnorm=False,
            append=False,
            parang=True,
        )

        print(">>>>Applying calibration")
        applycal(
            vis=splitms1,
            field=fld,
            spw="",
            gaintable=[caltab1],
            gainfield=[""],
            interp=["nearest"],
            calwt=False,
            applymode="calflagstrict",
            parang=True,
        )

        # First selfcal cycle
        print(">>>>First selfcal cycle<<<<")
        default("clean")

        clean(
            vis=splitms1,
            imagename=filename1,
            field=fld,
            spw="",
            smallscalebias=0.6,
            interactive=False,
            mask=["A569-clean_im_LA2.mask"],
            imsize=512,
            cell="4.5arcsec",
            phasecenter=phasecnt,
            stokes="I",
            weighting="natural",
            robust=0.0,
            uvtaper=False,
            outertaper=[""],
            innertaper=["1.0"],
            niter=100,
            threshold="3.0mJy",
            npercycle=100,
            nterms=2,
            usescratch=True,
        )

#############################################################################
