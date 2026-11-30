# -*- coding: utf-8 -*-
"""
Calibração com split dos calibradores

Pipeline de calibração (importfitsidi, setjy, bandpass, gaincal, fluxscale, applycal,
split) com chaves lógicas para ligar/desligar cada etapa.

Rodar dentro do CASA: casa -c calib_split_fixed.py  (ou, no shell do CASA, exec(open('calib_split_fixed.py').read())).

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

from __future__ import print_function  # compatível com CASA 5 (Python 2) e CASA 6 (Python 3)

import os
import numpy as np

# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------
#
# 			                     CALIBRATOR REDUCTION WITH SPLIT
#
# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------
# Specify observation details:

visname1 = "FSMACSJ1752.MS"  # input measurement set

ami_arr = "SA"  # which array? [SA/LA]

cal_obs = "3C286"  # primary calibrator
cal_sec = "J1753+6809"  # secondary calibrator
target = "MACSJ1752"  # target field

# specify field ids:
targ = "1"  # A400 : Target Field
pcal = "0"  # 3C147 : Primary Calibrator
scal = "2"  # J : Secondary Calibrator
REF = "1"  # Reference antenna [0 = SA1]

# define logical flags for deciding which steps to turn on
gain1 = True
doplot = True
delay = True
bndps = True
gain2 = True
flag1 = True
image = True

# ----------------------------------------------------------------------------------------

print("Importing amihelpers...")

# Helper tasks from the group (fixscan, setjy_ami, gencal_rain, ...).
# Point the MYTASKS environment variable to your copy of mytasks.py.
MYTASKS = os.environ.get("MYTASKS", "mytasks.py")
exec(open(MYTASKS).read())

print("Converting to .MS file...")
importfitsidi(
    fitsidifile=["3C286-160512.idi", "MACSJ1752+4440NE-160512.idi"],
    vis="MACSJ1752+4440NE-160512.MS",
)
fixscan(vis="MACSJ1752+4440NE-160512.MS", outputvis=visname1)

# ----------------------------------------------------------------------------------------


# ---------------------------------------------------------------------------------------
# Get going:
print("")
print("")
print(">>>Begining calibration of " + cal_obs)
print("")

# ---------------------------------------------------------------------------------------
# flag visibilities with zero weight:
print("Flagging zero weight data: flagdata()")
if not os.path.exists(visname1 + ".flagversions/flags.flagdata_1"):
    flagdata(
        vis=visname1,
        field="",
        mode="clip",
        datacolumn="weight_spectrum",
        clipzeros=True,
        action="apply",
        display="none",
        flagbackup=True,
    )

# --------------------------------------
# flagdata for strong narrow band RFI:

mywinsize = 3  # specify window size for RFI flagging

print("Flagging narrow band RFI: flagdata()")
flagdata(
    vis=visname1,
    mode="rflag",
    ntime="scan",
    combinescans=False,
    datacolumn="data",
    winsize=mywinsize,
    timedevscale=5.0,
    freqdevscale=5.0,
    action="apply",
    display="",
    flagbackup=False,
)

visname = "FSMACSJ1752AV.MS"

print("Averaging data...")
split(
    vis=visname1,
    outputvis=visname,
    field="",
    spw="",
    scan="",
    antenna="",
    datacolumn="data",
    width=64,
)


# --------------------------------------
# fix state_ids to -1 to avoid errors due to missing STATE table
# print "Fixing STATE table"
# tb.open(visname, nomodify=False)
# nrows=tb.nrows()
# tb.putcol(columnname='STATE_ID', value=-1*np.ones((nrows)))
# tb.unlock()
# tb.close()


# --------------------------------------
# set the flux scale:
print("Setting the flux scale: setjy()")
setjy(vis=visname, field=pcal, standard="Perley-Butler 2013")

# --------------------------------------
# initial phase cal:
if gain1:
    print("Doing initial phase calibration: gaincal() --> G0")
    caltab = "G0-" + cal_obs
    if os.path.exists(caltab):
        rmtables(caltab)
    gaincal(
        vis=visname,
        field=pcal,
        caltable=caltab,
        solint="120s",
        spw="0,1",
        refant=REF,
        minblperant=1,
        minsnr=2.0,
        solnorm=False,
        gaintype="G",
        calmode="p",
    )

    if doplot:
        # plot solutions:
        plotcal(
            caltable="G0-" + cal_obs,
            xaxis="time",
            yaxis="phase",
            subplot=521,
            iteration="antenna",
            showgui=False,
            figfile="G0-" + cal_obs + "-phs.png",
            plotrange=[0, 0, -180, 180],
        )


# --------------------------------------
# delay calibration:
if delay:
    print("Doing delay calibration: gaincal() --> K0")
    caltab = "K0-" + cal_obs
    if os.path.exists(caltab):
        rmtables(caltab)
    gaincal(
        vis=visname,
        field=pcal,
        caltable="K0-" + cal_obs,
        solint="inf",
        minblperant=1,
        minsnr=3.0,
        refant=REF,
        gaintype="K",
        spw="0,1",
        gaintable=["G0-" + cal_obs],
        solnorm=False,
    )

    if doplot:
        # plot solutions:
        plotcal(
            caltable="K0-" + cal_obs,
            xaxis="antenna",
            yaxis="delay",
            subplot=111,
            iteration="",
            showgui=False,
            figfile="K0-" + cal_obs + ".png",
            plotrange=[],
        )


# --------------------------------------
# bandpass calibration:
if bndps:
    print("Doing bandpass calibration: bandpass() --> B0")
    caltab = "B0-" + cal_obs
    if os.path.exists(caltab):
        rmtables(caltab)
    bandpass(
        vis=visname,
        field=pcal,
        caltable="B0-" + cal_obs,
        solint="inf",
        minblperant=1,
        minsnr=0.0,
        refant=REF,
        bandtype="B",
        spw="0,1",
        gaintable=["G0-" + cal_obs, "K0-" + cal_obs],
        solnorm=False,
        fillgaps=0,
    )

    if doplot:
        # plot solutions:
        plotcal(
            caltable="B0-" + cal_obs,
            xaxis="freq",
            yaxis="amp",
            subplot=521,
            iteration="antenna",
            showgui=False,
            figfile="B0-" + cal_obs + "-amp.png",
            plotrange=[],
        )

        # plot solutions:
        plotcal(
            caltable="B0-" + cal_obs,
            xaxis="freq",
            yaxis="phase",
            subplot=521,
            iteration="antenna",
            showgui=False,
            figfile="B0-" + cal_obs + "-phs.png",
            plotrange=[],
        )


# --------------------------------------
# gain calibration:
if gain2:
    print("Doing gain calibration: gaincal() --> G1")
    caltab = "G1-" + cal_obs
    if os.path.exists(caltab):
        rmtables(caltab)
    gaincal(
        vis=visname,
        field=pcal,
        caltable="G1-" + cal_obs,
        solint="120s",
        minblperant=3,
        minsnr=3.0,
        refant=REF,
        calmode="ap",
        gaintable=["K0-" + cal_obs, "B0-" + cal_obs],
        gaintype="G",
    )

    if doplot:
        # plot solutions:
        plotcal(
            caltable="G1-" + cal_obs,
            xaxis="time",
            yaxis="amp",
            subplot=521,
            iteration="antenna",
            showgui=False,
            figfile="G1-" + cal_obs + "-amp.png",
            plotrange=[],
        )

        # plot solutions:
        plotcal(
            caltable="G1-" + cal_obs,
            xaxis="time",
            yaxis="phase",
            subplot=521,
            iteration="antenna",
            showgui=False,
            figfile="G1-" + cal_obs + "-phs.png",
            plotrange=[],
        )


# --------------------------------------
# make a map to check the imaging:
print("Applying calibration: applycal()")
applycal(
    vis=visname,
    field=pcal,
    gaintable=["K0-" + cal_obs, "B0-" + cal_obs, "G1-" + cal_obs],
    interp=["nearest", "nearest", "linear"],
    calwt=[False, False, False],
    parang=False,
    flagbackup=True,
)


# --------------------------------------
# do some flagging:
if flag1:
    print("Doing a bit of flagging on primary")
    flagdata(vis=visname, mode="rflag", datacolumn="corrected", action="apply", display="none")


# --------------------------------------
# make a dirty image for house-keeping:
if image:
    print("Making a dirty image: clean() --> " + cal_obs + ".image")
    os.system("rm -rf " + cal_obs + "_im.* \n")
    clean(
        vis=visname,
        field=pcal,
        imagename=cal_obs + "_im",
        spw="",
        mode="mfs",
        niter=0,
        imsize=512,
        cell="15arcsec",
        interactive=False,
    )


# ---------------------------------------------------------------------------------------
# Get going:
print("")
print("")
print(">>>Begining Secondary Calibration of calibration of " + cal_sec)
print("")


# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------

# Applycal

print("Applying calibration: applycal()")
applycal(
    vis=visname,
    gaintable=["K0-" + cal_obs, "B0-" + cal_obs, "G1-" + cal_obs],
    interp=["nearest", "nearest", "linear"],
    calwt=[False, False, False],
    parang=False,
    flagbackup=True,
)

# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------

# Flagdata
if gain1:
    print("Doing initial phase calibration: gaincal() --> G0")
    caltab = "G0-" + cal_obs
    # if os.path.exists(caltab): rmtables(caltab)
    gaincal(
        vis=visname,
        field=pcal,
        caltable=caltab,
        solint="120s",
        spw="0,1",
        refant=REF,
        minblperant=1,
        minsnr=2.0,
        solnorm=False,
        gaintype="G",
        calmode="p",
    )

    if doplot:
        # plot solutions:
        plotcal(
            caltable="G0-" + cal_obs,
            xaxis="time",
            yaxis="phase",
            subplot=521,
            iteration="antenna",
            showgui=False,
            figfile="G0-" + cal_obs + "-phs2.png",
            plotrange=[0, 0, -180, 180],
        )


# --------------------------------------

# mywinsize = 3			# specify window size for RFI flagging

print("Flagging narrow band RFI: flagdata()")
flagdata(
    vis=visname,
    mode="rflag",
    field=scal,
    datacolumn="corrected",  # winsize=mywinsize, \
    action="apply",
    display="none",
)


# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------

# Clearcal

# Clear the corrected data column but flagged data remains

print("Clearing corrected data column but leaving flagged data: clearcal()")
clearcal(vis=visname, field=scal)

# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------

# Gaincal

# Finds complex gain solutions for the secondary calibrator

if gain1:
    print("Finding complex gain solutions for secondary calibrator: gaincal() --> G1")
    caltab = "G1-" + cal_obs
    # 	if os.path.exists(caltab): rmtables(caltab)
    gaincal(
        vis=visname,
        caltable=caltab,
        field=scal,
        combine="obs",
        solint="120s",  # spw='', \
        minblperant=3,
        minsnr=3.0,
        refant=REF,
        calmode="ap",
        gaintable=["K0-" + cal_obs, "B0-" + cal_obs],
        gaintype="G",
        append=True,
    )

    if doplot:
        # plot solutions:
        plotcal(
            caltable="G1-" + cal_obs,
            xaxis="time",
            yaxis="phase",
            subplot=521,
            iteration="antenna",
            showgui=False,
            figfile="G1-" + cal_obs + "-phs2.png",
            plotrange=[0, 0, -180, 180],
        )

        plotcal(
            caltable="G1-" + cal_obs,
            xaxis="time",
            yaxis="amp",
            subplot=521,
            iteration="antenna",
            showgui=False,
            figfile="G1-" + cal_obs + "-amp2.png",
            plotrange=[0, 0, -180, 180],
        )


# --------------------------------------
# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------

# Fluxscale

# Sets the absolute amplitudes for the secondary calibrator

print("Setting the absolute amplitudes for the secondary calibrator: fluxscal()")
caltab = "G1-" + cal_obs
# if os.path.exists(caltab): rmtables(caltab)
fluxscale(vis=visname, caltable=caltab, fluxtable="F1-" + cal_obs, reference=pcal, transfer=scal)


# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------

# Applycal

# To check if this has worked you should apply the calibration solutions to both the
# target field and the secondary calibrator

print("Apply calibration solutions to the secondary calibrator: applycal()")
applycal(
    vis=visname,
    gaintable=["K0-" + cal_obs, "B0-" + cal_obs, "F1-" + cal_obs],
    field=scal,
    gainfield=[pcal, pcal, scal],
    interp=["nearest", "nearest", "linear"],
    calwt=[False, False, False],
    parang=False,
    flagbackup=True,
)

print("Apply calibration solutions to the target: applycal()")
applycal(
    vis=visname,
    gaintable=["K0-" + cal_obs, "B0-" + cal_obs, "F1-" + cal_obs],
    field=targ,
    gainfield=[pcal, pcal, scal],
    interp=["nearest", "nearest", "linear"],
    calwt=[False, False, False],
    parang=False,
    flagbackup=True,
)

# ---------------------------------------------------------------------------------------

visname2 = "FSMACSJ1752AV2.MS"

print("Averaging data...")
split(
    vis=visname,
    outputvis=visname2,
    field="",
    spw="",
    scan="",
    antenna="",
    datacolumn="corrected",
    width=4,
)


# ---------------------------------------------------------------------------------------

# Clean

# Image both the secondary and the target source


if image:
    print("Making a dirty secondary calibrator image: clean() --> " + cal_sec + ".image")
    os.system("rm -rf " + cal_sec + "_im.* \n")
    clean(
        vis=visname2,
        field=scal,
        imagename=cal_sec + "_im",
        spw="0,1",
        mode="mfs",
        niter=0,
        imsize=512,
        cell="15arcsec",
        interactive=False,
    )

    print("Making a dirty target image: clean() --> " + target + ".image")
    os.system("rm -rf " + target + "_im.* \n")
    clean(
        vis=visname2,
        field=targ,
        imagename=target + "_im",
        spw="0,1",
        mode="mfs",
        niter=0,
        imsize=512,
        cell="15arcsec",
        interactive=False,
    )


print("Done. Please visit 'Dank Memes' for more details")
