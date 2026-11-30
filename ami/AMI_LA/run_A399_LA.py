# -*- coding: utf-8 -*-
"""
Roteiro da redução do AMI-LA para o A399

Chama em sequência load_data, flag_data, calibrate_data, image_LA_fields e o PyBDSF.

Rodar dentro do CASA: casa -c run_A399_LA.py  (ou, no shell do CASA, exec(open('run_A399_LA.py').read())).

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

from __future__ import print_function  # compatível com CASA 5 (Python 2) e CASA 6 (Python 3)

import os, sys

from timeit import default_timer as timer

runclean = True

begin = timer()


if runclean:
    os.system("rm -rf ../DATA/*  \n")
    os.system("rm -rf ../CALIBRATION/*  \n")

exec(compile(open("load_data.py", "rb").read(), "load_data.py", "exec"))
exec(compile(open("flag_data.py", "rb").read(), "flag_data.py", "exec"))
exec(compile(open("calibrate_data.py", "rb").read(), "calibrate_data.py", "exec"))
exec(compile(open("image_LA_fields.py", "rb").read(), "image_LA_fields.py", "exec"))
os.system("rm -rf *_LA-FLATN.FITS")
os.system("mv ../DATA/*-UV.FITS  ../SCRIPTS/  \n")
os.system("sh flatn_*.sh  \n")
# in PyBDSF
exec(compile(open("run_pybdsm.py", "rb").read(), "run_pybdsm.py", "exec"))
# in CASAPy

exec(compile(open("pybdsm2ann.py", "rb").read(), "pybdsm2ann.py", "exec"))
exec(compile(open("pybdsm2cl_ATT_gaussian.py", "rb").read(), "pybdsm2cl_ATT_gaussian.py", "exec"))

os.system("rm -rf casa*.log \n")
os.system("rm -rf ipython*.log \n")
os.system("rm -rf *.last \n")

end = timer()

print("This script took ", end - begin, " sec")
