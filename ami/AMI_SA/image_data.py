# -*- coding: utf-8 -*-
"""
Imageamento dos dados do AMI-SA

clean do alvo calibrado.

Rodar dentro do CASA: casa -c image_data.py  (ou, no shell do CASA, exec(open('image_data.py').read())).

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

from __future__ import print_function  # compatível com CASA 5 (Python 2) e CASA 6 (Python 3)

import os
import numpy as np
from timeit import default_timer as timer

# Helper tasks from the group (fixscan, setjy_ami, gencal_rain, ...).
# Point the MYTASKS environment variable to your copy of mytasks.py.
MYTASKS = os.environ.get("MYTASKS", "mytasks.py")
exec(open(MYTASKS).read())

# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------

cal_obs = "3C286"
cal_sec = "J0309+1029"
target = "A75"

# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------

datadir = "../DATA/"
visname = datadir + target + ".ms"
msfits = datadir + target + "-uv.fits"

# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------

# Optional steps:
imag1 = True  # make CASA image for field

# ---------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------


begin = timer()

if imag1:

    print("Making an image of " + target + " SA field: clean() --> " + datadir + target + "_im.*")
    os.system("rm -rf " + datadir + target + "_im.* \n")
    default(clean)
    clean(
        vis=visname,
        imagename=datadir + target + "_im",
        spw="",
        field="",
        mode="mfs",
        niter=0,
        imsize=512,
        cell="4arcsec",
        interactive=False,
    )


end = timer()
length = end - begin

print("Imaging took ", length, " sec")
