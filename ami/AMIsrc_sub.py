# -*- coding: utf-8 -*-
"""
Subtração de fontes pontuais combinando AMI-SA e AMI-LA

Usa o modelo de fontes brilhantes do SA e das imagens de alta resolução do LA para
subtrair fontes pontuais no plano uv (ft + uvsub) e revelar o sinal SZ do aglomerado.

Rodar dentro do CASA: casa -c AMIsrc_sub.py  (ou, no shell do CASA, exec(open('AMIsrc_sub.py').read())).

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

from __future__ import print_function  # compatível com CASA 5 (Python 2) e CASA 6 (Python 3)

import numpy as np

import sys

splitms = "A376.ms"
refantenna = "1"


"""
###################### SA-MAPS ##################################

# Perform an standard subtraction in SA image in order to extract the bright sources in the target field. It will create a new model which will be used to extract remaining sources in LA-map/model.

# in casa:
# Copy your full field mask  
print "Opening the full mask of the target field >>>>>"
ia.open('A1314-clean_im3.image')

#myRGn = just the sources of interest in (Create manually the region "crtf" file)
myRGN=rg.fromtextfile(filename='SA-central_src_rgn.crtf',shape=ia.shape(),csys=ia.coordsys().torecord())
print "Setting the pixels in region >>>>>"
ia.set( pixels = 0, region = myRGN )
ia.close()




print " CASA immath in action..."

immath(imagename = ['A1314-SA-160517_clean.model', 'A1314-SA-160517_clean.mask'], mode = 'evalexpr',  expr = 'IM0*IM1', varnames = '', outfile = 'A1314-SA-subtracted.model', mask = '', region = '', box = '', chans = '', stokes = '')



#FT task
print ">>>>FT task over Original MS"
default('ft')
ft(vis = splitms,field = '',spw ='', usescratch = True, incremental = False,  model='A1314-SA-subtracted.model') # component list?

#UVSUB task

print " Subtracting Original MS"
default('uvsub')
uvsub(vis = splitms, reverse = False)


clean(vis = splitms, imagename='A1314_SA_subtracted.im', field = '', phasecenter = [''],  imsize=512, gridmode='widefield', threshold = '3.0mJy', interactive = False, mask=[''], wprojplanes=256, multiscale=[],  mode='mfs', nterms=1, niter = 50, cell='4.5arcsec', stokes='I', weighting='natural', robust=0.0, uvtaper=False,outertaper=[''],usescratch=False)


###################### LA-MAPS ##################################

# The next step will vanish the remaining sources not detected by SA cleaning. 

# The main concern is to keep the map as clean as possible from any contamination from extended sources that may interfere in the SZ map signature.

# in casa:
# Copy your full field mask  
print "Opening the full mask of the target field >>>>>"
ia.open('A1314_LA_PBcorrected.image')

#myRGn = just the sources of interest in (Create manually the region "crtf" file)
myRGN=rg.fromtextfile(filename='LA-central_src_rgn.crtf',shape=ia.shape(),csys=ia.coordsys().torecord())
print "Setting the pixels in region >>>>>"
ia.set( pixels = 0, region = myRGN )
ia.close()




print " CASA immath in action..."

immath(imagename = ['A1314-LA-160517_clean.model', 'A1314-LA-160517_clean.mask'], mode = 'evalexpr',  expr = 'IM0*IM1', varnames = '', outfile = 'A1314-LA-subtracted.model', mask = '', region = '', box = '', chans = '', stokes = '')


"""
# FT task
print(">>>>FT task over Original MS")
default("ft")
ft(
    vis=splitms,
    field="",
    spw="",
    usescratch=True,
    incremental=False,
    model="",
    complist="A376-LA-160531_gaussian.cl",
)

# UVSUB task

print(" Subtracting Original MS")
default("uvsub")
uvsub(vis=splitms, reverse=False)


# new image check
# print ">>>>Preparing the NEW SKY MODEL for checking. make sure the unwelcome source was subtracted! "
# unwelcome src phasecenter = ['J2000 01h57m41.122 -10d43m25.955']


default("clean")
clean(
    vis=splitms,
    imagename="A376_SA+LA_Gaussian-subtracted.im",
    field="",
    phasecenter=[""],
    imsize=512,
    interactive=False,
    mask=[""],
    multiscale=[],
    mode="mfs",
    nterms=1,
    niter=5000,
    cell="4.5arcsec",
    stokes="I",
    weighting="natural",
    robust=0.0,
    uvtaper=False,
    outertaper=[""],
    usescratch=False,
)
