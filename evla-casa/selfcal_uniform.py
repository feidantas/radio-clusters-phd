# -*- coding: utf-8 -*-
"""
Self-cal com pesagem uniforme (EVLA)

Ciclos de auto-calibração do campo A222/A223.

Rodar dentro do CASA: casa -c selfcal_uniform.py  (ou, no shell do CASA, exec(open('selfcal_uniform.py').read())).

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

from __future__ import print_function  # compatível com CASA 5 (Python 2) e CASA 6 (Python 3)

import numpy as np

import sys, os

originalms = "14B-248-Hanning.MS"


splitms1 = "14B-248-target-uniform.MS"

refantenna = "ea28"

print("....Splitting target in corrected spw=4~13")
split(
    vis=originalms,
    outputvis=splitms1,
    datacolumn="corrected",
    field="2",
    spw="4~13",
    timebin="0s",
    keepflags=True,
    keepmms=False,
)


print(">>>Doing some flagging on target field")
flagdata(
    vis=splitms1,
    mode="rflag",
    datacolumn="data",
    field="",
    spw="",
    timedevscale=5.0,
    freqdevscale=5.0,
)

print(">>>>Cleaning Original MS")
default("clean")
clean(
    vis=splitms1,
    imagename="A222-A223.im",
    field="",
    spw="",
    gridmode="widefield",
    threshold="0.0mJy",
    mask="A222-A223-deep4.im.mask",
    wprojplanes=256,
    multiscale=[],
    imsize=2048,
    cell="8arcsec",
    stokes="I",
    weighting="briggs",
    robust=0.0,
    niter=1000000,
)

raise SystemExit("Parada intencional do script")
# Try an interactivre=True

# execute EVLA component list

print(">>>>Reseting calibration in avg data...")
clearcal(vis=splitms1, field="")
# rms= 0.00527

print(" >>>>FT task over average data (all sources)")
ft(vis=splitms1, field="", spw="", model=[""], complist="A222-A223_evla.cl", incremental=False)
# total integration time= 8616s
# elapsed time = 7328s
print(" >>>>gaintable solutions (selfcal1.Gp)")
gaincal(
    vis=splitms1,
    caltable="EVLA-selfcal1.Gp",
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
    vis=splitms1,
    field="",
    spw="",
    gaintable=["EVLA-selfcal1.Gp"],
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
    imagename="EVLA-selfcal1",
    field="",
    spw="",
    phasecenter=[""],
    imsize=2048,
    niter=10000,
    gridmode="widefield",
    mask=["A222-A223-deep4.im.mask"],
    threshold="0.0mJy",
    wprojplanes=256,
    cell="20arcsec",
    stokes="I",
    weighting="briggs",
    robust=0.0,
)
