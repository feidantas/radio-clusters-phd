# -*- coding: utf-8 -*-
"""
Importação dos dados do AMI-LA

Importa os arquivos .idi (alvo e calibrador), aplica a correção do medidor de chuva e
corrige os números de scan.

Rodar dentro do CASA: casa -c load_data.py  (ou, no shell do CASA, exec(open('load_data.py').read())).

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

from __future__ import print_function  # compatível com CASA 5 (Python 2) e CASA 6 (Python 3)

import os
from timeit import default_timer as timer

begin = timer()

# Helper tasks from the group (fixscan, setjy_ami, gencal_rain, ...).
# Point the MYTASKS environment variable to your copy of mytasks.py.
MYTASKS = os.environ.get("MYTASKS", "mytasks.py")
exec(open(MYTASKS).read())

# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------

AMI_DATA = os.environ.get("AMI_DATA", ".")  # folder with the raw .idi files
target_idi = os.path.join(AMI_DATA, "Clarke_Clusters/LA/A399-160912.idi")
pcal_idi = os.path.join(AMI_DATA, "Calibrators/LA/3C286-160912.idi")

# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------

cal_obs = "3C286"
cal_sec = "J0256+1334"
target = "A399"

# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------

datadir = "../DATA/"
# caldir = '../CALIBRATION/'
caldir = datadir

# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------

origvis = datadir + target + "_wc.MS"  # 'wc'  = 'with calibrator'
visname = datadir + target + "_fxd.MS"  # 'fxd' = 'scan numbers fixed'

# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------

if not os.path.exists(origvis):
    print("Importing the data from FITSIDI --> MS: importfitsidi()")
    os.system("rm -rf temp.*  \n")
    importfitsidi(fitsidifile=[pcal_idi], vis=datadir + "temp1.ms")
    if not os.path.exists(cal_obs + ".rain"):
        try:
            mytsys = []
            gencal_rain(
                vis=datadir + "temp1.ms",
                fitsidifile=pcal_idi,
                caltable=caldir + cal_obs + ".rain",
                continuum=True,
                tsys=mytsys,
            )

            print("Making raingauge table for calibrator  --> " + cal_obs + ".rain: gencal_rain()")
            plotcal(
                caltable=caldir + cal_obs + ".rain",
                xaxis="time",
                yaxis="amp",
                figfile=caldir + cal_obs + "_rain.png",
                showgui=False,
            )

        except:
            # No rain gauge table attached to FITS file, rain gauge correction already applied
            print("This must be a pre-[161101] observation")
            print("Raingauge applied to FITSIDI directly")
            pass

    importfitsidi(fitsidifile=[target_idi], vis=datadir + "temp2.ms")
    if not os.path.exists(target + ".rain"):
        try:
            mytsys = []
            gencal_rain(
                vis=datadir + "temp2.ms",
                fitsidifile=target_idi,
                caltable=caldir + target + ".rain",
                continuum=True,
                tsys=mytsys,
            )

            print("Making raingauge table for target  --> " + target + ".rain: gencal_rain()")
            plotcal(
                caltable=caldir + cal_obs + ".rain",
                xaxis="time",
                yaxis="amp",
                figfile=caldir + cal_obs + "_rain.png",
                showgui=False,
            )
        except:
            # No rain gauge table attached to FITS file, rain gauge correction already applied
            print("This must be a pre-[161101] observation")
            print("Raingauge applied to FITSIDI directly")
            pass

    concat(vis=[datadir + "temp1.ms", datadir + "temp2.ms"], concatvis=origvis)
    os.system("rm -rf temp* \n")
    print(">>> Created: " + origvis)


# ---
# Fix scan numbers in MS:
if not os.path.exists(visname):
    print("Fixing the scan numbers: fixscan()")
    fixscan(vis=origvis, outputvis=visname)
    print(">>> Created: " + visname)


end = timer()

print("Loading took ", end - begin, " sec")
