# -*- coding: utf-8 -*-
"""
Ciclos de auto-calibração (self-cal) para dados do AMI-SA

Executa vários ciclos gaincal → applycal → clean, refinando as soluções de fase e
amplitude a cada ciclo (exemplo: aglomerado A569).

Rodar dentro do CASA: casa -c AMI-SA_selfcal.py  (ou, no shell do CASA, exec(open('AMI-SA_selfcal.py').read())).

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

from __future__ import print_function  # compatível com CASA 5 (Python 2) e CASA 6 (Python 3)

import numpy as np

import sys, os

splitms1 = "A569.ms"
SC1_imagename = "A569-SC1_im"
SC2_imagename = "A569-SC2_im"
SC3_imagename = "A569-SC3_im"
SC4_imagename = "A569-SC4_im"
SC5_imagename = "A569-SC5_im"
SC6_imagename = "A569-SC6_im"
SC7_imagename = "A569-SC7_im"
SC8_imagename = "A569-SC8_im"
SC9_imagename = "A569-SC9_im"

refantenna = "1"  # SA1


# 1st Selfcal
# clearcal(vis =splitms1)

# os.system('rm -rf LF_SC1.Gp \n')
# os.system('rm -rf A569-SC1_im.* \n')

print("....creating 1st  image")
clean(
    vis=splitms1,
    imagename="A569-SA-im",
    field="",
    phasecenter=["J2000 07h09m07.784 +48d36m58.314"],
    imsize=512,
    gridmode="",
    threshold="0.5mJy",
    interactive=True,
    mask=[""],
    niter=500,
    cell="15.0arcsec",
    stokes="I",
    weighting="natural",
    usescratch=True,
)


print(" >>>>gaintable solutions (selfcal1.Gp)")
gaincal(
    vis=splitms1,
    caltable="LF_SC1.Gp",
    field="",
    spw="",
    solint="120s",
    minsnr=3.0,
    selectdata=True,
    gaintype="G",
    calmode="ap",
    refant=refantenna,
    solnorm=False,
    append=False,
    parang=False,
)

print(">>>>Applying calibration")
applycal(
    vis=splitms1,
    field="",
    spw="",
    gaintable=["LF_SC1.Gp"],
    gainfield=[""],
    interp=["nearest"],
    calwt=False,
    parang=False,
)


# First selfcal cycle
print(">>>>First selfcal cycle<<<<")
default("clean")

clean(
    vis=splitms1,
    imagename=SC1_imagename,
    field="",
    phasecenter=["J2000 07h09m07.784 +48d36m58.314"],
    imsize=512,
    gridmode="",
    threshold="0.5mJy",
    interactive=True,
    mask=[""],
    niter=500,
    cell="15.0arcsec",
    stokes="I",
    weighting="natural",
    usescratch=True,
)


"""
# 2nd Selfcal


print " >>>>gaintable solutions (selfcal2.Gp)"
gaincal(vis =splitms1,caltable='LF_SC2.Gp',field = '',spw ='', solint='30s', minsnr=3.0, selectdata=True, gaintype='G', calmode='ap', refant=refantenna, solnorm=False, append=False, parang=False)

print ">>>>Applying calibration"
applycal(vis = splitms1,field = '',spw ='', gaintable = ['LF_SC2.Gp'], gainfield = [''],interp=['nearest'], calwt=False,parang=False)

#First selfcal cycle
print ">>>>First selfcal cycle<<<<"
default('clean')

clean(vis = splitms1, imagename=SC2_imagename, field = '', phasecenter = ['J2000 07h09m07.784 +48d36m58.314'],  imsize=512, gridmode='', threshold = '0.5mJy', interactive = True, mask=[''],niter = 500, cell='15.0arcsec', stokes='I', weighting='natural',usescratch=True)



# 3rd Selfcal


print " >>>>gaintable solutions (selfcal3.Gp)"
gaincal(vis =splitms1,caltable='LF_SC3.Gp',field = '',spw ='', solint='6500s', minsnr=3.0, selectdata=True, gaintype='G', calmode='p', refant=refantenna, solnorm=False, append=False, parang=False)

print ">>>>Applying calibration"
applycal(vis = splitms1,field = '',spw ='', gaintable = ['LF_SC3.Gp'], gainfield = [''],interp=['nearest'], calwt=False,parang=False)

#First selfcal cycle
print ">>>>First selfcal cycle<<<<"
default('clean')

clean(vis = splitms1, imagename=SC3_imagename, field = '', phasecenter = ['J2000 07h09m07.784 +48d36m58.314'],  imsize=512, gridmode='', threshold = '0.0mJy', interactive = True, mask=[''],niter = 500, cell='4.5arcsec', stokes='I', weighting='natural',usescratch=True)

# 4th Selfcal


print " >>>>gaintable solutions (selfcal4.Gp)"
gaincal(vis =splitms1,caltable='LF_SC4.Gp',field = '',spw ='', solint='3250s', minsnr=3.0, selectdata=True, gaintype='G', calmode='p', refant=refantenna, solnorm=False, append=False, parang=False)

print ">>>>Applying calibration"
applycal(vis = splitms1,field = '',spw ='', gaintable = ['LF_SC4.Gp'], gainfield = [''],interp=['nearest'], calwt=False,parang=False)

#First selfcal cycle
print ">>>>First selfcal cycle<<<<"
default('clean')

clean(vis = splitms1, imagename=SC4_imagename, field = '', phasecenter = ['J2000 07h09m07.784 +48d36m58.314'],  imsize=512, gridmode='', threshold = '0.0mJy', interactive = True, mask=[''],niter = 500, cell='4.5arcsec', stokes='I', weighting='natural',usescratch=True)


# 5th Selfcal


print " >>>>gaintable solutions (selfcal5.Gp)"
gaincal(vis =splitms1,caltable='LF_SC5.Gp',field = '',spw ='', solint='1600s', minsnr=3.0, selectdata=True, gaintype='G', calmode='p', refant=refantenna, solnorm=False, append=False, parang=False)

print ">>>>Applying calibration"
applycal(vis = splitms1,field = '',spw ='', gaintable = ['LF_SC5.Gp'], gainfield = [''],interp=['nearest'], calwt=False,parang=False)

#First selfcal cycle
print ">>>>First selfcal cycle<<<<"
default('clean')

clean(vis = splitms1, imagename=SC5_imagename, field = '', phasecenter = ['J2000 07h09m07.784 +48d36m58.314'],  imsize=512, gridmode='', threshold = '0.0mJy', interactive = True, mask=[''],niter = 500, cell='4.5arcsec', stokes='I', weighting='natural',usescratch=True)

# 6th Selfcal


print " >>>>gaintable solutions (selfcal6.Gp)"
gaincal(vis =splitms1,caltable='LF_SC6.Gp',field = '',spw ='', solint='800s', minsnr=3.0, selectdata=True, gaintype='G', calmode='p', refant=refantenna, solnorm=False, append=False, parang=False)

print ">>>>Applying calibration"
applycal(vis = splitms1,field = '',spw ='', gaintable = ['LF_SC6.Gp'], gainfield = [''],interp=['nearest'], calwt=False,parang=False)

#First selfcal cycle
print ">>>>First selfcal cycle<<<<"
default('clean')

clean(vis = splitms1, imagename=SC6_imagename, field = '', phasecenter = ['J2000 07h09m07.784 +48d36m58.314'],  imsize=512, gridmode='', threshold = '0.0mJy', interactive = True, mask=[''],niter = 500, cell='4.5arcsec', stokes='I', weighting='natural',usescratch=True)


# 7th Selfcal


print " >>>>gaintable solutions (selfcal7.Gp)"
gaincal(vis =splitms1,caltable='LF_SC7.Gp',field = '',spw ='', solint='400s', minsnr=3.0, selectdata=True, gaintype='G', calmode='p', refant=refantenna, solnorm=False, append=False, parang=False)

print ">>>>Applying calibration"
applycal(vis = splitms1,field = '',spw ='', gaintable = ['LF_SC7.Gp'], gainfield = [''],interp=['nearest'], calwt=False,parang=False)

#First selfcal cycle
print ">>>>First selfcal cycle<<<<"
default('clean')

clean(vis = splitms1, imagename=SC7_imagename, field = '', phasecenter = ['J2000 07h09m07.784 +48d36m58.314'],  imsize=512, gridmode='', threshold = '0.0mJy', interactive = True, mask=[''],niter = 500, cell='4.5arcsec', stokes='I', weighting='natural',usescratch=True)


# 8th Selfcal


print " >>>>gaintable solutions (selfcal8.Gp)"
gaincal(vis =splitms1,caltable='LF_SC8.Gp',field = '',spw ='', solint='200s', minsnr=3.0, selectdata=True, gaintype='G', calmode='p', refant=refantenna, solnorm=False, append=False, parang=False)

print ">>>>Applying calibration"
applycal(vis = splitms1,field = '',spw ='', gaintable = ['LF_SC8.Gp'], gainfield = [''],interp=['nearest'], calwt=False,parang=False)

#First selfcal cycle
print ">>>>First selfcal cycle<<<<"
default('clean')

clean(vis = splitms1, imagename=SC8_imagename, field = '', phasecenter = ['J2000 07h09m07.784 +48d36m58.314'],  imsize=512, gridmode='', threshold = '0.0mJy', interactive = True, mask=[''],niter = 500, cell='4.5arcsec', stokes='I', weighting='natural',usescratch=True)


# 9th Selfcal


print " >>>>gaintable solutions (selfcal9.Gp)"
gaincal(vis =splitms1,caltable='LF_SC9.Gp',field = '',spw ='', solint='120s', minsnr=3.0, selectdata=True, gaintype='G', calmode='p', refant=refantenna, solnorm=False, append=False, parang=False)

print ">>>>Applying calibration"
applycal(vis = splitms1,field = '',spw ='', gaintable = ['LF_SC9.Gp'], gainfield = [''],interp=['nearest'], calwt=False,parang=False)

#First selfcal cycle
print ">>>>First selfcal cycle<<<<"
default('clean')

clean(vis = splitms1, imagename=SC9_imagename, field = '', phasecenter = ['J2000 07h09m07.784 +48d36m58.314'],  imsize=512, gridmode='', threshold = '0.0mJy', interactive = True, mask=[''],niter = 500, cell='4.5arcsec', stokes='I', weighting='natural',usescratch=True)
"""
