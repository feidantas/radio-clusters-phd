# -*- coding: utf-8 -*-
"""
Gerador de scripts de imageamento para o AIPS

Escreve arquivos RUN do AIPS (IMAGR, FLATN, IMEAN, KNTR, LWPLA...) para imagear e
combinar mosaicos do AMI. Depende dos módulos general_tools e uvfits_tools (não
incluídos).

Rodar com Python 3: python aipsrun.py

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

import os, sys
from astropy.io import fits as pyfits
import numpy as np
from general_tools import *
from uvfits_tools import scan_weights, check_pointings
from ami_params import *

aips_len = 12  # max AIPS string length


def writeheader(out, outfile, indir):
    out.write("**TO RUN YOU NEED TO SET UP AIPS WITH: \n")
    out.write("**startaips \n")
    out.write("**setenv DATA " + "'" + indir + "'" + "\n")
    # out.write('**setenv LOCALAIPS /opt/aips/LOCAL \n')
    out.write("**setenv RUNFIL " + "'" + indir + "'" + "\n")
    out.write("**aips notv\n")
    out.write("**RUN " + str(outfile) + "\n")


def loadfile(out, infile, indir):
    out.write("recat \n")
    out.write("task 'fitld' ; default \n")
    out.write("datain " + "'DATA:" + indir + "/" + infile + "\n")
    outname, ext = os.path.splitext(infile)
    if len(outname) > aips_len:
        outname = outname[:aips_len]
    out.write("outname " + "'" + outname + "\n")
    out.write("go fitld; wait fitld\n")
    out.write("recat\n")


def getn(out, outname, datatype, inseq=0):
    out.write("inname '" + outname + "\n")
    out.write("inclass '" + datatype + "'\n")
    out.write("inseq " + str(inseq) + "\n")


def findcentre(f):
    try:
        RA_deg = f[0].header["OBSRA"]
        DEC_deg = f[0].header["OBSDEC"]
    except KeyError:  # CASA output format, get coordinates from source table
        RA_deg = circ_map_cen(f["aips su"].data["RAEPO"])
        DEC_deg = (np.min(f["aips su"].data["DECEPO"]) + np.max(f["aips su"].data["DECEPO"])) / 2.0
    # Separate the coordinate fields with , instead of spaces to avoid problems if the dec is negative
    RA_str = dec2sex(RA_deg / 15.0, 1).replace(":", ", ")
    DEC_str = dec2sex(DEC_deg, 0).replace(":", ", ")
    # Bug in flatn with negative decs near 0
    test = DEC_str.split(", ")
    if test[0][0] == "-" and int(test[0]) == 0:
        if int(test[1]) == 0 and int(test[2]) != 0:
            DEC_str = test[0][1:] + ", " + test[1] + ", -" + test[2]
        elif int(test[1]) != 0:
            DEC_str = test[0][1:] + ", -" + test[1] + ", " + test[2]
        else:
            DEC_str = test[0][1:] + ", " + test[1] + ", " + test[2]
    coord = RA_str + ", " + DEC_str
    print("Centre coordinates are", coord)
    try:
        ra = f["aips su"].data.field("raepo")
        dec = f["aips su"].data.field("decepo")
        ra_dist = circ_max_diff(ra) * np.cos(
            min(dec) / 180.0 * np.pi
        )  # use min_dec to get max sepn
        dec_dist = np.max(dec) - np.min(dec)
    except KeyError:
        ra_dist = 0.0
        dec_dist = 0.0

    return coord, ra_dist, dec_dist


def lwpla(out, outname, outtype, outfile):
    out.write("task 'lwpla'; default\n")
    getn(out, outname, outtype)
    out.write("outfile 'DATA:" + outfile + "\n")
    out.write("go lwpla; wait lwpla\n")


def imagr(
    out, uvname, this_if, this_chan, chan_name, this_point, flux, imagr_params, boxfile="", nchav=1
):
    out.write("task 'imagr'; default\n")
    getn(out, uvname, "UVDATA")
    out.write("sources(1)='" + this_point + "\n")
    if this_if == -1 and this_chan == -1:
        # Continuum
        out.write("bif 0; eif 0\n")
        out.write("bchan 0; echan 0\n")
    else:
        # AIPS is 1-based
        out.write("bif " + str(this_if + 1) + "; eif " + str(this_if + 1) + "\n")
        out.write("bchan " + str(this_chan + 1) + "; echan " + str(this_chan + 1) + "\n")
    out.write("nchav " + str(nchav) + "\n")
    # Pointings all have to have the same name to be combined by flatn
    mapname = uvname + "c" + chan_name
    if len(mapname) > aips_len:
        # Distinguishing features of the pointing ids are likely to be at the end
        mapname = mapname[len(mapname) - aips_len :]
    out.write("outname '" + mapname + "\n")
    out.write("cellsize " + imagr_params["cellsize"] + "\n")
    out.write("imsize " + imagr_params["imsize"] + "\n")
    out.write("uvtaper 0 0\n")
    out.write("uvwtfn 'na'\n")
    out.write("niter 2000\n")
    out.write("flux " + str(flux) + "\n")
    out.write("imagrprm(1)=" + imagr_params["dish_diam"] + "\n")
    out.write("dotv -1\n")
    out.write("boxfile '" + boxfile + "\n")
    out.write("go imagr; wait imagr\n")
    out.write("recat\n")
    return mapname


def restart_imagr(out, flux, outseq):
    out.write("tget imagr\n")
    out.write("bcomp 2000,0\n")
    out.write("outver 1\n")
    out.write("outseq " + str(outseq) + "\n")
    out.write("niter 4000\n")
    out.write("nboxes 0\n")
    out.write("boxfile ''\n")
    out.write("flux " + str(flux) + "\n")
    out.write("go imagr; wait imagr\n")
    out.write("recat\n")


def imean(out, mapname, maptype, inseq, blc=[0, 0], trc=[0, 0]):
    out.write("task 'imean'; default\n")
    getn(out, mapname, maptype, inseq)
    out.write("dotv -1\n")
    out.write("blc " + str(blc[0]) + "," + str(blc[1]) + "\n")
    out.write("trc " + str(trc[0]) + "," + str(trc[1]) + "\n")
    out.write("go imean; wait imean\n")


def flatn(out, mapname, num_maps, imsize_x, imsize_y, cen_coord, pbparm_str, optype=""):
    out.write("task 'flatn'; default\n")
    getn(out, mapname, "ICL001", 1)
    out.write("nmaps " + str(num_maps) + "\n")
    out.write("outname '" + mapname + "\n")
    out.write("imsize " + str(imsize_x) + "," + str(imsize_y) + "\n")
    out.write("coordina " + cen_coord + "\n")
    out.write("optype '" + optype + "'\n")
    out.write("pbparm " + pbparm_str + "\n")
    out.write("go flatn; wait flatn\n")
    out.write("recat\n")


def zap(out, inname, inclass, inseq, intype):
    out.write("task 'zap'; default\n")
    getn(out, inname, inclass, inseq)
    out.write("intype '" + intype + "'\n")
    out.write("go zap; wait zap\n")
    out.write("recat\n")


def fitab(out, mapname, maptype, inseq, outfile):
    out.write("task 'fitab'; default\n")
    getn(out, mapname, maptype, inseq)
    out.write("dataout 'DATA:" + outfile + "\n")
    out.write("go fitab; wait fitab\n")


def kntr(out, mapname, maptype, inseq, stfact, clev="pixstd", blc=[0, 0], trc=[0, 0]):
    out.write("task 'kntr'; default\n")
    getn(out, mapname, maptype, inseq)
    out.write("dovect -1; dogrey -1\n")
    out.write("blc " + str(blc[0]) + "," + str(blc[1]) + "\n")
    out.write("trc " + str(trc[0]) + "," + str(trc[1]) + "\n")
    out.write("clev = " + str(clev) + "\n")
    out.write("levs -10, -9, -8, -7, -6, -5, -4, -3, -2, 2, 3, 4, 5, 6, 7, 8, 9, 10\n")
    out.write("stvers 0\n")
    out.write("stfact " + str(stfact) + "\n")
    out.write("dotv -1\n")
    out.write("tvchan 0\n")
    out.write("go kntr; wait kntr\n")


def clrmsg(out):
    out.write("task 'clrmsg'; default\n")
    out.write("prnum -1\n")
    out.write("go clrmsg\n")


def run_imagr(
    out,
    chan_wts,
    use_weights,
    basename,
    indir,
    iif,
    ichan,
    chan_name,
    pointlist,
    imagr_params,
    boxes,
    nchav,
    imsize_x,
    imsize_y,
    cen_coord,
    pbparm_str,
    inc_star,
):
    basename1 = basename
    if len(basename) > aips_len:
        basename1 = basename1[:aips_len]
    npoint = len(chan_wts)
    num_maps = len(np.nonzero(chan_wts)[0])
    imap = 0
    for i in range(npoint):
        if chan_wts[i] == 0.0:
            # No data, or else pointing is not required
            continue
        imap += 1
        # Set initial flux level to clean to
        if use_weights:
            flux1 = 3 / np.sqrt(chan_wts[i])
        else:
            flux1 = -1
        # Initial rough clean to get a better estimation of the noise level, no boxes
        mapname = imagr(
            out, basename1, iif, ichan, chan_name, pointlist[i], flux1, imagr_params, "", nchav
        )
        # Get noise estimate
        imean(out, mapname, "ICL001", imap)
        # Find any box files
        boxfile = ""
        for box in boxes:
            if (pointlist[i] in box) or (npoint == 1):
                if box != "empty":
                    if boxfile != "":
                        print("Help - more than one boxfile found for pointing", pointlist[i])
                        print("Just using", boxfile)
                    else:
                        boxfile += box
        # Delete the initial version
        zap(out, mapname, "ICL001", imap, "MA")
        zap(out, mapname, "IBM001", imap, "MA")
        # Reclean, to 3x the estimated noise level or 1x if with boxes
        fact = "3"
        if boxfile != "":
            fact = "1"
        mapname = imagr(
            out,
            basename1,
            iif,
            ichan,
            chan_name,
            pointlist[i],
            fact + "*pixstd",
            imagr_params,
            boxfile,
            nchav,
        )
        if boxfile != "":
            # Take the boxes off and keep cleaning to 3xpixstd
            restart_imagr(out, "3*pixstd", imap)
        # Get final noise estimate
        imean(out, mapname, "ICL001", imap)

    maptype = "ICL001"
    if npoint > 1 and num_maps > 0:
        maptype = "FLATN"
        # Create the raster and noise map
        flatn(out, mapname, num_maps, imsize_x, imsize_y, cen_coord, pbparm_str)
        blc = [imsize_x * (1 / 2.0 - 1 / 5.0), imsize_y * (1 / 2.0 - 1 / 5.0)]
        trc = [imsize_x * (1 / 2.0 + 1 / 5.0), imsize_y * (1 / 2.0 + 1 / 5.0)]
        blc_plot = [0, 0]
        trc_plot = [0, 0]
    else:
        imsize = int(imagr_params["imsize"])
        blc = int(imsize * 0.625)
        trc = int(imsize * 0.9375)
        blc = [blc, blc]
        trc = [trc, trc]
        blc_plot = int(imsize * 0.390625)
        trc_plot = int(imsize * 0.609375)
        blc_plot = [blc_plot, blc_plot]
        trc_plot = [trc_plot, trc_plot]

    imean(out, mapname, maptype, 1, blc, trc)
    if inc_star == "y":
        out.write("task 'stars'; default\n")
        getn(out, mapname, maptype, 1)
        out.write("intext 'DATA:star.txt\n")
        out.write("stvers 0\n")
        out.write("go stars; wait stars\n")
    fitab(out, mapname, maptype, 1, indir + "/" + basename + "_aips__" + chan_name + ".fits")
    kntr(out, mapname, maptype, 1, imagr_params["stfactor"], "pixstd", blc_plot, trc_plot)
    lwpla(out, mapname, maptype, indir + "/" + basename + "_aips__" + chan_name + ".ps")

    if maptype == "FLATN":
        flatn(out, mapname, num_maps, imsize_x, imsize_y, cen_coord, pbparm_str, "NOIS")
        fitab(
            out, mapname, maptype, 2, indir + "/" + basename + "_aips_noise_" + chan_name + ".fits"
        )
        out.write("task 'comb'; default\n")
        getn(out, mapname, maptype, 1)
        out.write("in2name '" + mapname + "\n")
        out.write("in2class 'FLATN'\n")
        out.write("in2seq 2\n")
        out.write("opcode 'DIV'\n")
        out.write("aparm 1, 0\n")
        out.write("outname '" + mapname + "\n")
        out.write("go comb; wait comb\n")
        out.write("recat\n")
        if inc_star == "y":
            out.write("tget stars\n")
            getn(out, mapname, "DIV", 1)
            out.write("go stars; wait stars\n")
        fitab(
            out,
            mapname,
            "DIV",
            1,
            indir + "/" + basename + "_aips_sig2noise_" + chan_name + ".fits",
        )
        kntr(out, mapname, "DIV", 1, imagr_params["stfactor"], 1)
        lwpla(out, mapname, "DIV", indir + "/" + basename + "_aips_sig2noise_" + chan_name + ".ps")


def aipsrun(fitsfile, boxlist, weights, use_weights, imageall, inc_star):
    print("Creating aips template for", fitsfile)
    if use_weights == "n":
        use_weights = False
    else:
        use_weights = True

    f = pyfits.open(fitsfile)
    array = f[0].header["TELESCOP"]
    if "LA" in array.upper():
        array = "LA"
    elif "SA" in array.upper():
        array = "SA"
    else:
        raise RuntimeError("Unknown telescope " + array)

    # Sort out paths and file names
    indir, fname = os.path.split(fitsfile)
    basename, ext = os.path.splitext(fname)
    if indir == "":
        indir = "."
    indir = os.path.relpath(indir)

    outfile = indir + "/" + basename + ".aips"
    if check_outfile(outfile, "ask") == "continue":
        os.system("mv " + outfile + " " + outfile + ".old")

    out = open(outfile, "w")
    writeheader(out, outfile, indir)

    # Get the frequency information
    nchan = f[0].header["NAXIS4"]
    nif = 1
    if f[0].header["CTYPE5"] == "IF":
        nif = f[0].header["NAXIS5"]
    freqs = (
        f[0].header["CRVAL4"]
        + (np.arange(nchan * nif) - f[0].header["CRPIX4"] + 1) * f[0].header["CDELT4"]
    )
    cont_freq = get_freqs(1)[0]

    # Get primary beam information
    pbparms = np.atleast_2d(get_aips_parms(array, freqs * 1e-9))
    pbparms_cont = get_aips_parms(array, cont_freq * 1e-9)
    imagr_params = get_imagr_params(array)
    beam = get_primary_beam(array, freqs * 1e-9)

    # Get any box information
    try:
        boxes = ReadList(boxlist)
        for i, b in enumerate(boxes):
            if os.path.isabs(b):
                boxes[i] = "DATA:" + os.path.relpath(b)
            else:
                boxes[i] = "DATA:" + b.lstrip("./")
    except IOError:
        boxes = ["empty"]

    # Get the source information
    # Find the centre for the map
    cen_coord, RA_sep, dec_sep = findcentre(f)
    try:
        pointlist = f["aips su"].data["source"]
        multi = True
        # Set the imsize of the raster
        # Radius to 10% point of pointing, use widest beam
        pointing_rad = np.max(beam) * np.sqrt(2 * np.log(10)) / 60.0  # in deg
        x_sep = (RA_sep + 2 * pointing_rad) / float(imagr_params["cellsize"]) * 3600.0
        imsize_x = round(x_sep, -1) + 20  # round to the nearest 10 and add 20 for safety
        y_sep = (dec_sep + 2 * pointing_rad) / float(imagr_params["cellsize"]) * 3600.0
        imsize_y = round(y_sep, -1) + 20
    except KeyError:
        pointlist = [""]
        multi = False
        imsize_x = imagr_params["imsize"]
        imsize_y = imagr_params["imsize"]
    num = len(pointlist)

    loadfile(out, fname, indir)

    basename1 = basename
    if len(basename) > aips_len:
        basename1 = basename[:aips_len]

    if num > 1:
        # Sort and index the data to speed up the processing
        out.write("task 'uvsrt'; default\n")
        getn(out, basename1, "UVDATA")
        out.write("sort 'tb'\n")
        out.write("go uvsrt; wait uvsrt\n")
        zap(out, basename1, "UVDATA", 0, "UV")
        out.write("task 'indxr'; default\n")
        getn(out, basename1, "UVSRT")
        out.write("go indxr; wait indxr\n")
        out.write("task 'rename'; default\n")
        getn(out, basename1, "UVSRT")
        out.write("outclass 'UVDATA'\n")
        out.write("go rename\n")

    # Plot uv-coverage and visibility amplitude
    out.write("task 'uvplt'; default\n")
    getn(out, basename1, "UVDATA")
    # Plot no more than 8 channels and every 10th visibility
    out.write("nchav " + str(nchan * nif / 8) + "\n")
    out.write("xinc 10\n")
    out.write("bparm 3 1\n")
    out.write("do3col 1\n")
    out.write("dotv -1\n")
    out.write("go uvplt; wait uvplt\n")
    # Make a hard copy
    lwpla(out, basename1, "UVDATA", indir + "/" + basename + "uvplt_amp.ps")
    out.write("tget uvplt\n")
    out.write("bparm 6 7\n")
    out.write("go uvplt; wait uvplt\n")
    lwpla(out, basename1, "UVDATA", indir + "/" + basename + "uvplt_uv.ps")

    npbparms = np.shape(pbparms)[1]
    # Map all channels separately
    if imageall == "y" and nchan > 1:
        for iif in range(nif):
            for ichan in range(nchan):
                clrmsg(out)
                chan_num = iif * nchan + ichan
                chan_name = str(chan_num + 1)
                chan_wts = weights[chan_num, :]
                pbparm_str = "0.1,1" + (",%.5e" * npbparms) % tuple(pbparms[chan_num, :])
                run_imagr(
                    out,
                    chan_wts,
                    use_weights,
                    basename,
                    indir,
                    iif,
                    ichan,
                    chan_name,
                    pointlist,
                    imagr_params,
                    boxes,
                    1,
                    imsize_x,
                    imsize_y,
                    cen_coord,
                    pbparm_str,
                    inc_star,
                )
    # Map continuum
    pbparm_str = "0.1,1" + (",%.5e" * npbparms) % tuple(pbparms_cont)
    clrmsg(out)
    run_imagr(
        out,
        np.sum(weights, axis=0),
        use_weights,
        basename,
        indir,
        -1,
        -1,
        "a",
        pointlist,
        imagr_params,
        boxes,
        nchan * nif,
        imsize_x,
        imsize_y,
        cen_coord,
        pbparm_str,
        inc_star,
    )
    out.close()
    return outfile


# main:
if __name__ == "__main__":

    try:
        infile = sys.argv[1]
    except IndexError:
        infile = input("Enter uvfits file: ").strip()

    use_weights = yes_no("Use weights to calculate initial noise levels to clean to", "y")
    weights = scan_weights(infile, infile + "_weights")
    n_pointings = np.shape(weights)[1]

    if n_pointings > 1:
        pointings = eval(
            input(
                "Enter pointings to map [all]:\n all - all pointings are mapped\n filename - pointing numbers to map are read from the file, one per line\n list - enter pointing numbers separated by whitespace\n"
            )
        )
        pointings = pointings or "all"
        pointings, pointlist = check_pointings(infile, pointings)
        weights_i_want = np.zeros_like(weights)
        for p in pointings:
            weights_i_want[:, p] = weights[:, p]
        weights = weights_i_want

    print(
        "CLEAN boxes can be entered from file, must be in (or in a sub-directory of) the current directory"
    )
    boxlist = eval(input("Enter file containing list of boxfiles (or enter for none): "))

    imageall = yes_no("image all channels", "y")
    inc_star = yes_no("Use star.txt file", "y")
    if inc_star == "y":
        os.system("touch star.txt")  # make sure file exists so script doesn't crash

    outfile = aipsrun(infile, boxlist, weights, use_weights, imageall, inc_star)

    sys.exit(0)
