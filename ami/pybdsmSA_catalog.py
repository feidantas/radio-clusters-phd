# -*- coding: utf-8 -*-
"""
Catálogo de fontes com PyBDSF

Detecta fontes na imagem (limiar 5σ pico / 3σ ilha, mapa de rms) e salva o catálogo em
CSV.

Rodar com Python 3: python pybdsmSA_catalog.py

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

import bdsf  # PyBDSF (successor of PyBDSM)

filename = "A119-SC1_im.image.fits"
outfile = "A119-SA-161018.csv"

img = bdsf.process_image(
    filename,
    advanced_opts=True,
    output_opts=True,
    rms_map=True,
    savefits_rmsim=True,
    rms_box=(40, 10),
    thresh="hard",
    thresh_isl=3.0,
    thresh_pix=5.0,
)

img.write_catalog(outfile=outfile, format="csv", clobber=True)
