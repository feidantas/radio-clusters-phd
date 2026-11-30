# -*- coding: utf-8 -*-
"""
Subtração de fontes pontuais com imagem de alta resolução

Faz uma imagem só com as linhas de base longas (fontes compactas), subtrai esse modelo
dos dados e refaz imagens com taper e multiescala para a emissão estendida.

Rodar dentro do CASA: casa -c subtract_point_sources.py  (ou, no shell do CASA, exec(open('subtract_point_sources.py').read())).

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

from __future__ import print_function  # compatível com CASA 5 (Python 2) e CASA 6 (Python 3)

activems = "WHLJ013901_28_084_29_newscript.ms"
target = "WHLJ013901"

# This script assumes that the data in the DATA column is the corrected and calibrated data.
# If you have not split the CORRECTED_DATA into the DATA column, uncomment the two lines below.
# split(vis=activems, outputvis='WHLJ013901_28_084_29_cal.ms', datacolumn='corrected', width=1)
# activems = 'WHLJ013901_28_084_29_cal.ms'

# Make a tapered image before point-source subtraction.
# Change uvtaper, cell and imsize to suit your data.
clean(
    vis=activems,
    imagename=target + "_tapered_before_subtraction",
    field=target,
    uvrange="",
    niter=10000,
    imsize=1024,
    cell="6arcsec",
    gridmode="widefield",
    wprojplanes=256,
    mask="",
    weighting="natural",
    uvtaper=True,
    outertaper=["4klambda"],
)

# Make a high-resolution image (long baselines only). Change cell, imsize and uvrange.
clean(
    vis=activems,
    imagename=target + "_high_resolution",
    field=target,
    uvrange=">2klambda",
    niter=10000,
    imsize=2048,
    cell="1.5arcsec",
    gridmode="widefield",
    wprojplanes=256,
    mask="",
    weighting="natural",
)

# Fourier transform the high-resolution model into MODEL_DATA and subtract it.
ft(
    vis=activems,
    field=target,
    model=target + "_high_resolution.model",
    usescratch=True,
    incremental=False,
)
uvsub(vis=activems, reverse=False)

# Tapered image after subtraction.
clean(
    vis=activems,
    imagename=target + "_tapered_after_subtraction",
    field=target,
    uvrange="",
    niter=10000,
    imsize=1024,
    cell="6arcsec",
    gridmode="widefield",
    wprojplanes=256,
    mask="",
    weighting="natural",
    uvtaper=True,
    outertaper=["4klambda"],
)

# Tapered multi-scale image after subtraction.
clean(
    vis=activems,
    imagename=target + "_tapered_after_subtraction_plus_multi",
    field=target,
    uvrange="",
    niter=10000,
    imsize=1024,
    cell="6arcsec",
    gridmode="widefield",
    wprojplanes=256,
    mask="",
    multiscale=[0, 6, 12, 18],
    weighting="natural",
    uvtaper=True,
    outertaper=["4klambda"],
)

# This script requires tweaking to tailor it to different datasets. The subtraction works
# better with a mask: image the high-resolution data interactively to draw one, then set
# mask='<your mask>'.
