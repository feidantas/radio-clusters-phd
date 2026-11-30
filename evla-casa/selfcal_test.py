# -*- coding: utf-8 -*-
"""
Self-cal com subtração da fonte problemática

Isola uma fonte brilhante com uma máscara, subtrai as demais e testa a auto-calibração
nela.

Rodar dentro do CASA: casa -c selfcal_test.py  (ou, no shell do CASA, exec(open('selfcal_test.py').read())).

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

from __future__ import print_function  # compatível com CASA 5 (Python 2) e CASA 6 (Python 3)

import numpy as np

import sys, os

originalms = "14B-248-CALIB_TARGET.MS"

splitms1 = "14B-248-sourceAsub.MS"

splitms2 = "14B-248-allsrcbut_A.MS"

refantenna = "ea28"

print(">>>>Reseting calibration in avg data...")
clearcal(vis=originalms, field="")

split(vis=originalms, outputvis=splitms1, datacolumn="corrected", keepflags=True)

########################################################################
########################################################################

# Primary beam correction

from recipes import makepb

makepb.makePB(
    vis=splitms1, field="", imtemplate="A222-A223-deep4.im.image", outimage="EVLA.pb", pblimit=0.2
)

# in casa:
# Copy your full field mask
print("Opening the full mask of the target field >>>>>")
ia.open("A222-A223-deep4.im.mask")


# myRgn = just the source interested in (Create manually the region "crtf" file)
myRGN = rg.fromtextfile(
    filename="1st_src_rgn.crtf", shape=ia.shape(), csys=ia.coordsys().torecord()
)
print("Setting the pixels in region >>>>>")
ia.set(pixels=0, region=myRGN)
ia.close()


# immath ( model, new mask)
# A222-A223-ALLSKY-1.im.mask = all sources but the problematic source mask

print(" CASA immath in action...")

immath(
    imagename=["A222-A223-deep4.im.mask", "A222-A223-deep4.im.model"],
    mode="evalexpr",
    expr="IM0*IM1",
    varnames="",
    outfile="sourcesBUT-A.model",
    mask="",
    region="",
    box="",
    chans="",
    stokes="",
)


# FT task
print(">>>>FT task over Original MS")
default("ft")
ft(vis=splitms1, field="", spw="", usescratch=True, incremental=False, model="sourcesBUT-A.model")

# UVSUB task

print(" Subtracting Original MS")
default("uvsub")
uvsub(vis=splitms1, reverse=False)


# new image check
print(
    ">>>>Preparing the NEW SKY MODEL for checking. make sure the unwelcome source was subtracted! "
)
# unwelcome src phasecenter = ['J2000 01h57m41.122 -10d43m25.955']


clean(
    vis=splitms1,
    imagename="A222-A223_A.im",
    field="",
    phasecenter=[""],
    imsize=2048,
    gridmode="widefield",
    threshold="0.0mJy",
    interactive=False,
    mask=["EVLA-1.im.mask"],
    wprojplanes=256,
    multiscale=[0, 3, 6, 9],
    mode="mfs",
    nterms=2,
    niter=10000,
    cell="20arcsec",
    stokes="I",
    weighting="briggs",
    robust=0.0,
)

########################################################################
########################################################################

raise SystemExit("Parada intencional do script")
split(vis=splitms1, outputvis=splitms2, datacolumn="corrected", keepflags=True)

########################################################################
########################################################################

# 1st self-cal attemption without src A
# execute EVLA component list
# rms= ???

print(" >>>>FT task over average data (all sources)")
ft(vis=splitms2, field="", spw="", model=[""], complist="A222-A223_evla.cl", incremental=False)
# total integration time= 8616s
# elapsed time = 7328s
print(" >>>>gaintable solutions (selfcal1.Gp)")
gaincal(
    vis=splitms2,
    caltable="allsrc-A.Gp",
    field="",
    spw="",
    solint="inf",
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
    vis=splitms2,
    field="",
    spw="",
    gaintable=["allsrc-A.Gp"],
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
    vis=splitms2,
    imagename="Src_A-selfcal1",
    field="",
    spw="",
    phasecenter=[""],
    imsize=2048,
    niter=15000,
    gridmode="widefield",
    mask=["EVLA-1.im.mask"],
    threshold="0.0mJy",
    wprojplanes=256,
    cell="20arcsec",
    stokes="I",
    weighting="briggs",
    robust=0.0,
)
