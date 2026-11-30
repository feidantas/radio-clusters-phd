# -*- coding: utf-8 -*-
"""
Flagging automático de RFI em dados do AMI

Cria um modelo da interferência (RFI) a partir de uma região da imagem, transforma para
o plano uv e marca (flag) as linhas de base cuja amplitude média passa de 3× a média do
scan.

Rodar dentro do CASA: casa -c AMI_flag.py  (ou, no shell do CASA, exec(open('AMI_flag.py').read())).

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

from __future__ import print_function  # compatível com CASA 5 (Python 2) e CASA 6 (Python 3)

import numpy as np

imagename = "A2244_8chan_postflag1.image"  # NAME OF IMAGE WITH THE RFI
rfi_box = "rfi_box_2.crtf"  # NAME OF REGION WITH RFI
rfi_image = "rfi_box_2.image"  # NAME THAT WILL BE GIVEN TO THE SUBIMAGE OF RFI
activems = "A2244_8chan.ms"  # NAME OF MS TO FLAG
FIELD = "A2244"  # THE NAME OF YOUR TARGET

FIRST_SCAN, LAST_SCAN, SCAN_STEP = 3, 19, 2  # FIRST AND LAST SCAN NUMBERS IN YOUR MS
N_ANTENNAS = 10  # NUMBER OF ANTENNAS IN YOUR DATA
N_CHANNELS = 8  # NUMBER OF CHANNELS
THRESHOLD = 3.0  # a baseline is flagged if its mean amplitude > THRESHOLD x scan mean


print("Making model image of rfi ...")
ia.open(imagename)
myRGN = rg.fromtextfile(filename=rfi_box, shape=ia.shape(), csys=ia.coordsys().torecord())
ia.subimage(outfile=rfi_image, region=myRGN, overwrite=True)
ia.close()

print("FT rfi model...")
ft(
    vis=activems,
    field=FIELD,
    spw="",
    model=rfi_image,
    nterms=1,
    reffreq="",
    complist="",
    incremental=False,
    usescratch=True,
)

print("Saving old flagging...")
flagmanager(
    vis=activems,
    mode="save",
    versionname="BeforeAMIAutoFlag",
    oldname="",
    comment="",
    merge="replace",
)

print("Starting Automated Flagging")

ms.open(activems)
for x in range(FIRST_SCAN, LAST_SCAN, SCAN_STEP):
    BadBase = []
    ms.select({"scan_number": [x]})
    print("Flagging Scan: " + str(x))
    ms.selectchannel(N_CHANNELS, 0, 1, 1)
    amp = ms.getdata(["model_amplitude"])
    amp = amp["model_amplitude"]
    average = np.mean(amp[np.nonzero(amp)])
    sig = 3 * average
    print("The average amplitude is " + str(average) + " and 3sigma is " + str(sig))
    ms.selectinit(True)

    for a1 in range(0, N_ANTENNAS):
        for a2 in range(a1 + 1, N_ANTENNAS):
            ms.selectchannel(N_CHANNELS, 0, 1, 1)
            if not ms.select({"antenna1": [a1], "antenna2": [a2], "scan_number": [x]}):
                print("data already flagged for " + str(a1) + "&" + str(a2))
            else:
                base_amp = ms.getdata(["model_amplitude"])
                base_amp = base_amp["model_amplitude"]
                base_average = np.mean(base_amp[np.nonzero(base_amp)])
                print(
                    "Baseline Average for " + str(a1) + "&" + str(a2) + " is " + str(base_average)
                )
                if base_average / average > THRESHOLD:
                    BadBase.append(str(a1) + "&" + str(a2))
            ms.selectinit(True)

    if not BadBase:
        print("No Bad Baselines in scan " + str(x))
        casalog.post("No Bad Baselines in scan " + str(x))
    else:
        BadBase = ";".join(BadBase)
        print("SCAN: " + str(x) + " Bad Baselines: " + BadBase)
        casalog.post("SCAN: " + str(x) + " Bad Baselines: " + BadBase)
        flagdata(
            vis=activems,
            mode="manual",
            field=FIELD,
            spw="",
            antenna=BadBase,
            scan=str(x),
            action="apply",
            display="none",
            flagbackup=False,
        )

ms.close()
