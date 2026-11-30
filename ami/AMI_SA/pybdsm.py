# -*- coding: utf-8 -*-
"""
Catálogo de fontes com PyBDSF (AMI-SA)

Detecta fontes na imagem e salva o catálogo em CSV.

Rodar com Python 3: python pybdsm.py

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

import bdsf  # PyBDSF (successor of PyBDSM)

filename = "A1314PB.fits"
outfile = "A1314-LAPB-160517.csv"

img = bdsf.process_image(
    filename,
    advanced_opts=True,
    output_opts=True,
    rms_map=True,
    savefits_rmsim=True,
    rms_box=(60, 15),
    thresh="hard",
    thresh_isl=3.0,
    thresh_pix=5.0,
)

img.write_catalog(outfile=outfile, format="csv", clobber=True)
