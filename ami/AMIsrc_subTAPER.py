# -*- coding: utf-8 -*-
"""
Subtração de fontes e imagens com diferentes tapers (AMI)

Subtrai as fontes pontuais e gera imagens com tapers de 1 a 7 arcmin para realçar a
emissão estendida (SZ). Exemplo: A399.

Rodar dentro do CASA: casa -c AMIsrc_subTAPER.py  (ou, no shell do CASA, exec(open('AMIsrc_subTAPER.py').read())).

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

from __future__ import print_function  # compatível com CASA 5 (Python 2) e CASA 6 (Python 3)

import numpy as np

import sys

splitms = "A399.ms"
refantenna = "1"
# phasecenter = ['J2000 02h57m50.0 +13d03m16.461']

# make an tapered image before point subtraction. Change uvtaper and cellsize and imsize to suit your data
default("clean")
clean(
    vis=splitms,
    imagename="A399_SABefore_subtraction",
    field="",
    phasecenter=[""],
    imsize=512,
    interactive=True,
    threshold="0.5mJy",
    mask=[""],
    multiscale=[],
    mode="mfs",
    nterms=1,
    niter=500,
    cell="15.0arcsec",
    stokes="I",
    weighting="natural",
    robust=0.0,
    uvtaper=False,
    outertaper=[""],
    usescratch=False,
)


# Fourier transform in the model data
# FT task
print(">>>>FT task over Original MS")
default("ft")
ft(
    vis=splitms,
    field="",
    spw="",
    usescratch=True,
    incremental=False,
    model="",
    complist="A399-LA-160912_point-src.cl",
)


# Subtraction
# UVSUB task

print(" Subtracting Original MS")
default("uvsub")
uvsub(vis=splitms, reverse=False)


# make tapered image with subtraction
# find A399 viral radius;
# work out the angular size of the viral radius;
# specify taper in arcminutes

clean(
    vis=splitms,
    imagename="A399_after_subtraction",
    field="",
    phasecenter=[""],
    imsize=512,
    interactive=False,
    threshold="0.5mJy",
    mask=[""],
    multiscale=[],
    mode="mfs",
    nterms=1,
    niter=20,
    cell="15arcsec",
    stokes="I",
    weighting="natural",
    robust=0.0,
    gridmode="widefield",
    wprojplanes=256,
    uvrange="",
    uvtaper=False,
    outertaper=[""],
    usescratch=False,
)

clean(
    vis=splitms,
    imagename="A399_tapered_1arcmin_after_subtraction",
    field="",
    phasecenter=[""],
    imsize=512,
    interactive=False,
    threshold="0.5mJy",
    mask=[""],
    multiscale=[],
    mode="mfs",
    nterms=1,
    niter=20,
    cell="15arcsec",
    stokes="I",
    weighting="natural",
    robust=0.0,
    gridmode="widefield",
    wprojplanes=256,
    uvrange="",
    uvtaper=True,
    outertaper=["1arcmin"],
    usescratch=False,
)


clean(
    vis=splitms,
    imagename="A399_tapered_3arcmin_after_subtraction",
    field="",
    phasecenter=[""],
    imsize=512,
    interactive=False,
    threshold="0.5mJy",
    mask=[""],
    multiscale=[],
    mode="mfs",
    nterms=1,
    niter=20,
    cell="15arcsec",
    stokes="I",
    weighting="natural",
    robust=0.0,
    gridmode="widefield",
    wprojplanes=256,
    uvrange="",
    uvtaper=True,
    outertaper=["3arcmin"],
    usescratch=False,
)

default("clean")
clean(
    vis=splitms,
    imagename="A399_tapered_5arcmin_after_subtraction",
    field="",
    phasecenter=[""],
    imsize=512,
    interactive=False,
    threshold="0.5mJy",
    mask=[""],
    multiscale=[],
    mode="mfs",
    nterms=1,
    niter=20,
    cell="15arcsec",
    stokes="I",
    weighting="natural",
    robust=0.0,
    gridmode="widefield",
    wprojplanes=256,
    uvrange="",
    uvtaper=True,
    outertaper=["5arcmin"],
    usescratch=False,
)


default("clean")
clean(
    vis=splitms,
    imagename="A399_tapered_7arcmin_after_subtraction",
    field="",
    phasecenter=[""],
    imsize=512,
    interactive=False,
    threshold="0.5mJy",
    mask=[""],
    multiscale=[],
    mode="mfs",
    nterms=1,
    niter=20,
    cell="15arcsec",
    stokes="I",
    weighting="natural",
    robust=0.0,
    gridmode="widefield",
    wprojplanes=256,
    uvrange="",
    uvtaper=True,
    outertaper=["7arcmin"],
    usescratch=False,
)


default("clean")
clean(
    vis=splitms,
    imagename="A399_tapered_10arcmin_after_subtraction",
    field="",
    phasecenter=[""],
    imsize=512,
    interactive=False,
    threshold="0.5mJy",
    mask=[""],
    multiscale=[],
    mode="mfs",
    nterms=1,
    niter=20,
    cell="15arcsec",
    stokes="I",
    weighting="natural",
    robust=0.0,
    gridmode="widefield",
    wprojplanes=256,
    uvrange="",
    uvtaper=True,
    outertaper=["10arcmin"],
    usescratch=False,
)


default("clean")
clean(
    vis=splitms,
    imagename="A399_tapered_20arcmin_after_subtraction",
    field="",
    phasecenter=[""],
    imsize=512,
    interactive=False,
    threshold="0.5mJy",
    mask=[""],
    multiscale=[],
    mode="mfs",
    nterms=1,
    niter=20,
    cell="15arcsec",
    stokes="I",
    weighting="natural",
    robust=0.0,
    gridmode="widefield",
    wprojplanes=256,
    uvrange="",
    uvtaper=True,
    outertaper=["20arcmin"],
    usescratch=False,
)
