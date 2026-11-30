# -*- coding: utf-8 -*-
"""
Executa o PyBDSF via script de shell (AMI-SA)

Monta um script de shell a partir do pybdsm_template.sh e roda o PyBDSF na imagem do
alvo.

Rodar com Python 3: python run_pybdsm.py

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

import os
from timeit import default_timer as timer

begin = timer()

# ---------------------------------------------------------------------------------------

cal_obs = "3C286"
cal_sec = "J0042+2320"
target = "A75"

# ---------------------------------------------------------------------------------------

datadir = "../DATA/"
aipsname = datadir + target + "_LA-FLATN.FITS"
casaname = datadir + target + "_LA-FLATN"

# The LOFAR/PyBDSM environment must be loaded in the shell *before* running this
# script; os.system('source ...') runs in a subshell and does not persist, e.g.:
#   source /lofar/lofar-2_19/SL7/lofar/release/lofarinit.csh
#   source /lofar/lofar-2_19/SL7/init_env_release.csh

filename = target + "_pybdsm.sh"
print("Making bash script for PYBDSM:", filename)

with open("tmp.sh", "w") as bfile:
    bfile.write("#!/bin/sh \n\n\n\n")
    bfile.write("infile=" + aipsname + " \n")
    bfile.write("outfile=" + casaname + ".csv  \n")

os.system("cat tmp.sh pybdsm_template.sh > " + filename)
os.system("sh " + filename + " > " + target + "_pybdsm.log")

end = timer()
print("This script took ", end - begin, " sec")
