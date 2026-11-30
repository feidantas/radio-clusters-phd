# -*- coding: utf-8 -*-
"""
Pipeline completa de redução do AMI-LA

Da importação dos dados (importfitsidi) à imagem final: flagging, setjy, bandpass,
gaincal, fluxscale, applycal, split e clean de mosaicos.

Rodar dentro do CASA: casa -c new_AMI_reduction_LA.py  (ou, no shell do CASA, exec(open('new_AMI_reduction_LA.py').read())).

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

from __future__ import print_function  # compatível com CASA 5 (Python 2) e CASA 6 (Python 3)

import signal
import numpy as np
import matplotlib.pyplot as plt
import os, sys

# Helper tasks from the group (fixscan, setjy_ami, gencal_rain, ...).
# Point the MYTASKS environment variable to your copy of mytasks.py.
MYTASKS = os.environ.get("MYTASKS", "mytasks.py")
exec(open(MYTASKS).read())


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


# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------
#
# 			      STUFF THAT MAY NEED CHANGING
#
# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------


# Some useful parameters defining the channelization
bin_width = 64
nchan = 2048
nspw = 2
nbin = nchan / bin_width

# ---------------------------------------------------------------------------------------
target_idi = "A262-160627.idi"
pcal_idi = "3C147-160627.idi"
visname = "A262_fxd.MS"
ami_arr = "LA"

# ---------------------------------------------------------------------------------------

cal_obs = "3C147"
cal_sec = "J0742+5444"
target = "A262"

# ---------------------------------------------------------------------------------------
# identify contents:
targ = "3~63"  # A400 : Target Field
pcal = "0"  # 3C147 : Primary Calibrator
scal = "2"  # J : Secondary Calibrator
# ---------------------------------------------------------------------------------------

# Reference antenna:
REF = "1"  # SA1

# Frequency stuff:
SPW = ""

if SPW == "":
    spws = "all"
else:
    spws = str(SPW)
# ---------------------------------------------------------------------------------------

# --------------------------------------
# Calibration stuff:
setjyAMI = False
gain1 = True  # initial phase calibration
delay = True  # delay calibration
bndps = True  # bandpass calibration
gain2 = True  # complex gain calibration on primary
flag1 = True  # flag calibrated data
image = True  # make image of primary
gain3 = True  # phase and amp on phase calibrator
flux1 = True  # bootstrap fluxes
flag2 = True  # final flagging
mosaic = False  # mosaic imaging

doplot = True  # output plots of cal solutions


# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------
#
# 			                   SET PRIMARY BEAM
#
# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------


# Set up some array-dependent calibration parameters - these need some experimentation and tweaking
if ami_arr == "LA":
    PB = "0.09617deg"
    maxpb = "0.08764deg"
    flagtime = qa.quantity("5min")
    mytimebin = "60s"
else:
    mycell = "15arcsec"
    PB = "0.3387deg"
    maxpb = "0.3087deg"
    flagtime = qa.quantity("20min")
    mytimebin = "60s"

pbpars = vp.setpbgauss(
    telescope="AMI-" + ami_arr,
    dopb=True,
    halfwidth=PB,
    maxrad=maxpb,
    reffreq="15GHz",
    isthispb="PB",
)
# ---------------------------------------------------------------------------------------


# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------
#
# 			                     LOAD DATA
#
# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------


# ---
# Observation stuff:

# in this file:

origvis = target + "_wc.MS"  # 'wc'  = 'with calibrator'
visname = target + "_fxd.MS"  # 'fxd' = 'scan numbers fixed'
cnjname = target + "_cnj.MS"  # 'cnj' = 'visibilities conjugated'

# ---
# Import fits file
if not os.path.exists(origvis):
    print("Importing the data from FITSIDI --> MS: importfitsidi()")
    importfitsidi(fitsidifile=[pcal_idi, target_idi], vis=origvis)
    print(">>> Created: " + origvis)


# ---
# Fix scan numbers in MS:
if not os.path.exists(visname):
    print("Fixing the scan numbers: fixscan()")
    fixscan(vis=origvis, outputvis=visname)
    print(">>> Created: " + visname)

# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------
#
# 			                     CALIBRATOR REDUCTION
#
# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------


# Get going:
print("")
print("")
print(">>>Begining calibration of " + cal_obs)
# print 'This script calibrates: '+cal_obs+' spectral window(s): '+spws
print("")


# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------

msmd.open(visname)
nant = msmd.nantennas()
nchan_vis = msmd.nchan(0)
bin_fact = nchan / nchan_vis
tr = msmd.timerangeforobs(0)
obs_len = qa.sub(tr["end"]["m0"], tr["begin"]["m0"])  # observation length as a quantity
msmd.close()

# flag visibilities with zero weight:
if not os.path.exists(visname + ".flagversions/flags.flagdata_1"):
    flagdata(
        vis=visname,
        field="",
        mode="clip",
        datacolumn="weight_spectrum",
        clipzeros=True,
        action="apply",
        display="none",
        flagbackup=True,
    )

# First, on the full-resolution dataset, flag for very strong narrow-band RFI.
mywinsize = int(round(qa.div(obs_len, qa.convert(flagtime, qa.unit(obs_len)))["value"]))
if ami_arr == "SA":  # and date < ?
    # Try not to flag antenna/enclosure cross-talk signal
    # Flag on baselines separately as rms cuts are calculated over all baselines together
    for i in range(nant - 1):
        for j in range(i + 1, nant):
            flagdata(
                vis=visname,
                mode="rflag",
                ntime="scan",
                combinescans=False,
                datacolumn="data",
                winsize=mywinsize,
                timedevscale=10.0,
                freqdevscale=10.0,
                action="apply",
                display="",
                flagbackup=False,
                antenna=str(i) + "&" + str(j),
            )
            # comm='10 sigma rflag on single baselines'
else:
    flagdata(
        vis=visname,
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
    # comm='5 sigma rflag

new_bin_fact = 64
split(vis=visname, outputvis=target + "_avg.MS", datacolumn="data", width=new_bin_fact / bin_fact)
os.system("mv " + visname + " " + cal_obs + "_fullres.ms")
os.system("mv " + visname + ".flagversions " + cal_obs + "_fullres.ms.flagversions")
os.system("mv " + target + "_avg.MS " + visname)
bin_fact = new_bin_fact
nchan_vis = nchan / bin_fact

# fix state_ids to -1 to avoid errors due to missing STATE table
tb.open(visname, nomodify=False)
nrows = tb.nrows()
tb.putcol(columnname="STATE_ID", value=-1 * np.ones((nrows)))
tb.unlock()
tb.close()


# --------------------------------------
# set the flux scale:
if not setjyAMI:
    print("Setting the flux scale: setjy()")
    setjy(vis=visname, field=pcal, standard="Perley-Butler 2013")
else:
    print("Setting the flux scale: setjy_ami()")
    fluxpars = setjy_ami(vis=visname, do_plots=False)
    setjy(
        vis=visname,
        field=fluxpars["field"],
        standard="manual",
        fluxdensity=fluxpars["fluxdensity"],
        spix=fluxpars["spix"][0],
        reffreq=fluxpars["reffreq"],
    )


# --------------------------------------
# initial phase cal:\

chan1 = 1526 / bin_fact
chan2 = max(1546 / bin_fact, chan1 + 1)
chan1 = str(chan1)
chan2 = str(chan2)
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
        spw="0:" + chan1 + "~" + chan2 + ",1:" + chan1 + "~" + chan2,
        refant=REF,
        minblperant=1,
        minsnr=2.0,
        solnorm=False,
        gaintype="G",
        calmode="p",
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
        spw=SPW,
        gaintable=["G0-" + cal_obs],
        solnorm=False,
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
        spw=SPW,
        gaintable=["G0-" + cal_obs, "K0-" + cal_obs],
        solnorm=False,
        fillgaps=0,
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
# ---------------------------------------------------------------------------------------
#
# 			                    	TARGET CALIBRATION
#
# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------


# Get going:
print("")
print("")
print(">>>Begining calibration of " + target)
# print 'This script calibrates: '+cal_obs+' spectral window(s): '+spws
print("")


# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------


# apply primary solutions to secondary calibrator for flagging
print("Applying calibration to secondary: applycal()")
applycal(
    vis=visname,
    field=scal,
    gaintable=["K0-" + cal_obs, "B0-" + cal_obs, "G1-" + cal_obs],
    gainfield=[pcal, pcal, pcal],
    interp=["nearest", "nearest", "nearest"],
    calwt=[False, False, False],
    parang=False,
    flagbackup=True,
)

# do some flagging:
if flag1:
    print("Doing a bit of flagging on secondary")
    flagdata(
        vis=visname,
        field=scal,
        mode="rflag",
        datacolumn="corrected",
        action="apply",
        display="none",
    )

    print("clear calibrations")
    clearcal(vis=visname, field=scal)

# gain calibration:
if gain1:
    print("Appending secondary complex gain solutions: gaincal() --> G1-" + cal_obs)
    caltab = "G1-" + cal_obs
    # if os.path.exists(caltab): rmtables(caltab)
    gaincal(
        vis=visname,
        caltable=caltab,
        field=scal,
        combine="obs",
        solint="120s",
        minblperant=3,
        minsnr=0.0,
        refant=REF,
        calmode="ap",
        gaintable=["K0-" + cal_obs, "B0-" + cal_obs],
        gainfield=[pcal, pcal],
        interp=["nearest", "nearest"],
        gaintype="G",
        append=True,
    )


# transfer flux scale:
if flux1:
    print("Transferring flux scale: fluxscale() --> F1")
    caltab = "G1-" + cal_obs
    flxtab = "F1-" + cal_sec
    if os.path.exists(flxtab):
        rmtables(flxtab)
    myflux = fluxscale(
        vis=visname, caltable=caltab, fluxtable=flxtab, reference=pcal, transfer=scal
    )


# make a map to check the imaging:
print("Applying calibration to secondary: applycal()")
applycal(
    vis=visname,
    field=scal,
    gaintable=["K0-" + cal_obs, "B0-" + cal_obs, "F1-" + cal_sec],
    gainfield=[pcal, pcal, scal],
    interp=["nearest", "nearest", "linear"],
    calwt=[False, False, False],
    parang=False,
    flagbackup=True,
)

# make a map to check the imaging:
print("Applying calibration to target: applycal()")
applycal(
    vis=visname,
    field=targ,
    gaintable=["K0-" + cal_obs, "B0-" + cal_obs, "F1-" + cal_sec],
    gainfield=[pcal, pcal, scal],
    interp=["nearest", "nearest", "linear"],
    calwt=[False, False, False],
    parang=False,
    flagbackup=True,
)

bin_width = 8
split(vis=visname, outputvis=cal_sec + ".ms", field=scal, width=bin_width, datacolumn="corrected")
# fix state_ids to -1 to avoid errors due to missing STATE table
tb.open(cal_sec + ".ms", nomodify=False)
nrows = tb.nrows()
tb.putcol(columnname="STATE_ID", value=-1 * np.ones((nrows)))
tb.unlock()
tb.close()


split(vis=visname, outputvis=target + ".ms", field=targ, width=bin_width, datacolumn="corrected")
# fix state_ids to -1 to avoid errors due to missing STATE table
tb.open(target + ".ms", nomodify=False)
nrows = tb.nrows()
tb.putcol(columnname="STATE_ID", value=-1 * np.ones((nrows)))
tb.unlock()
tb.close()


print("Making an image of " + cal_sec + ": clean()")
os.system("rm -rf " + cal_sec + "_im.* \n")
default(clean)
clean(
    vis=cal_sec + ".ms",
    imagename=cal_sec + "-clean_im",
    spw="",
    field="",
    mode="mfs",
    niter=500,
    imsize=512,
    cell="15arcsec",
    interactive=False,
)

if mosaic:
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
# PLOTTING
if gain1:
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

if delay:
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

if bndps:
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

if gain2:
    if doplot:
        # plot solutions:
        plotcal(
            caltable="G1-" + cal_obs,
            field=pcal,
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
            field=pcal,
            xaxis="time",
            yaxis="phase",
            subplot=521,
            iteration="antenna",
            showgui=False,
            figfile="G1-" + cal_obs + "-phs.png",
            plotrange=[],
        )
if gain1:
    caltab = "G1-" + cal_obs
    if doplot:
        # plot solutions:
        plotcal(
            caltable=caltab,
            field="",
            xaxis="time",
            yaxis="amp",
            subplot=521,
            iteration="antenna",
            showgui=False,
            figfile="G1-" + cal_sec + "-amp.png",
            plotrange=[],
        )

        # plot solutions:
        plotcal(
            caltable=caltab,
            field="",
            xaxis="time",
            yaxis="phase",
            subplot=521,
            iteration="antenna",
            showgui=False,
            figfile="G1-" + cal_sec + "-phs.png",
            plotrange=[0, 0, -180, 180],
        )

os.kill(os.getpid(), signal.SIGINT)
