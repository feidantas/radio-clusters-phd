# -*- coding: utf-8 -*-
"""
Self-cal e subtração em ciclos (A222/A223)

Ciclos de clean, gaincal e applycal seguidos de subtração do modelo.

Rodar dentro do CASA: casa -c subtraction.py  (ou, no shell do CASA, exec(open('subtraction.py').read())).

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

from __future__ import print_function  # compatível com CASA 5 (Python 2) e CASA 6 (Python 3)

import numpy as np

import sys

originalms = "14B-248-CALIB_TARGET.MS"
refantenna = "ea28"


# Clean image
# Usescratch = True
# Update to MS (create model-data column)
"""
clearcal(vis = originalms)

print "1st cleaning in process"
clean(vis = originalms, imagename='A222-A223_red_A', field = '', phasecenter = [''],  imsize=2048, gridmode='widefield', threshold = '0.0mJy', interactive = False, mask=['A222-A223-Pybdsm-clean.mask'], wprojplanes=256, multiscale=[0,3,6,9,12],  mode='mfs', nterms=1, smallscalebias = 0.9, niter = 1000000, cell='6.5arcsec', stokes='I', weighting='briggs', robust=0.0, uvtaper=False,outertaper=[''],usescratch=False)


clearcal(vis = originalms)


#1st self-cal 

print " >>>>FT task over average data (all sources)"
default('ft')
ft(vis = originalms,field = '',spw ='', usescratch = False, incremental = False,  model=['A222-A223_red_A.model'], complist = '', nterms = 1)

print " >>>>gaintable solutions (selfcal1.Gp)"
gaincal(vis =originalms,caltable='Red-A1.Gp',field = '',spw ='', solint='inf', minsnr=3.0, selectdata=True, gaintype='G', calmode='p', refant=refantenna, solnorm=False, append=False, parang=True)

print ">>>>Applying calibration"
applycal(vis = originalms,field = '',spw ='', gaintable = ['Red-A.Gp'], gainfield = [''],interp=['nearest'], calwt=False,applymode='calflagstrict',parang=True)

#First selfcal cycle
print ">>>>First selfcal cycle<<<<"
default('clean')
clean(vis = originalms, imagename='A222-A223_SC_1_red_A', field = '', phasecenter = [''],  imsize=2048, gridmode='widefield', threshold = '0.8mJy', interactive = False, mask=['A222-A223-Pybdsm-clean.mask'], wprojplanes=256, multiscale=[0,3,6,9,12],  mode='mfs', nterms=1, smallscalebias = 0.9, niter = 1000000, cell='6.5arcsec', stokes='I', weighting='briggs', robust=0.0, uvtaper=False,outertaper=[''],usescratch=False)

# 2nd Selfcal
clearcal(vis = originalms)

print " >>>>FT task over average data (all sources)"
default('ft')
ft(vis = originalms,field = '',spw ='', usescratch = False, incremental = False,  model=['A222-A223_SC_1_red_A.model'], complist = '', nterms = 1)

print " >>>>gaintable solutions (selfcal2.Gp)"
gaincal(vis =originalms,caltable='Red-A2.Gp',field = '',spw ='', solint='3600s', minsnr=3.0, selectdata=True, gaintype='G', calmode='p', refant=refantenna, solnorm=False, append=False, parang=True)

print ">>>>Applying calibration"
applycal(vis = originalms,field = '',spw ='', gaintable = ['Red-A2.Gp'], gainfield = [''],interp=['nearest'], calwt=False,applymode='calflagstrict',parang=True)

#Second selfcal cycle
print ">>>>First selfcal cycle<<<<"
default('clean')
clean(vis = originalms, imagename='A222-A223_SC_2_red_A', field = '', phasecenter = [''],  imsize=2048, gridmode='widefield', threshold = '0.8mJy', interactive = False, mask=['A222-A223-Pybdsm-clean.mask'], wprojplanes=256, multiscale=[0,3,6,9,12],  mode='mfs', nterms=1, smallscalebias = 0.9, niter = 1000000, cell='6.5arcsec', stokes='I', weighting='briggs', robust=0.0, uvtaper=False,outertaper=[''],usescratch=False)

# 3rd Selfcal
clearcal(vis = originalms)

print " >>>>FT task over average data (all sources)"
default('ft')
ft(vis = originalms,field = '',spw ='', usescratch = False, incremental = False,  model=['A222-A223_SC_2_red_A.model'], complist = '', nterms = 1)

print " >>>>gaintable solutions (selfcal2.Gp)"
gaincal(vis =originalms,caltable='Red-A3.Gp',field = '',spw ='', solint='1800s', minsnr=3.0, selectdata=True, gaintype='G', calmode='p', refant=refantenna, solnorm=False, append=False, parang=True)

print ">>>>Applying calibration"
applycal(vis = originalms,field = '',spw ='', gaintable = ['Red-A3.Gp'], gainfield = [''],interp=['nearest'], calwt=False,applymode='calflagstrict',parang=True)

#Third selfcal cycle
print ">>>>First selfcal cycle<<<<"
default('clean')
clean(vis = originalms, imagename='A222-A223_SC_3_red_A', field = '', phasecenter = [''],  imsize=2048, gridmode='widefield', threshold = '0.8mJy', interactive = False, mask=['A222-A223-Pybdsm-clean.mask'], wprojplanes=256, multiscale=[0,3,6,9,12],  mode='mfs', nterms=1, smallscalebias = 0.9, niter = 1000000, cell='6.5arcsec', stokes='I', weighting='briggs', robust=0.0, uvtaper=False,outertaper=[''],usescratch=False)



# 4th Selfcal
clearcal(vis = originalms)

print " >>>>FT task over average data (all sources)"
default('ft')
ft(vis = originalms,field = '',spw ='', usescratch = False, incremental = False,  model=['A222-A223_SC_3_red_A.model'], complist = '', nterms = 1)

print " >>>>gaintable solutions (selfcal2.Gp)"
gaincal(vis =originalms,caltable='Red-A4.Gp',field = '',spw ='', solint='900s', minsnr=3.0, selectdata=True, gaintype='G', calmode='p', refant=refantenna, solnorm=False, append=False, parang=True)

print ">>>>Applying calibration"
applycal(vis = originalms,field = '',spw ='', gaintable = ['Red-A4.Gp'], gainfield = [''],interp=['nearest'], calwt=False,applymode='calflagstrict',parang=True)

#Fourth selfcal cycle
print ">>>>First selfcal cycle<<<<"
default('clean')
clean(vis = originalms, imagename='A222-A223_SC_4_red_A', field = '', phasecenter = [''],  imsize=2048, gridmode='widefield', threshold = '0.8mJy', interactive = False, mask=['A222-A223-Pybdsm-clean.mask'], wprojplanes=256, multiscale=[0,3,6,9,12],  mode='mfs', nterms=1, smallscalebias = 0.9, niter = 1000000, cell='6.5arcsec', stokes='I', weighting='briggs', robust=0.0, uvtaper=False,outertaper=[''],usescratch=False)


# 5th Selfcal
clearcal(vis = originalms)

print " >>>>FT task over average data (all sources)"
default('ft')
ft(vis = originalms,field = '',spw ='', usescratch = False, incremental = False,  model=['A222-A223_SC_4_red_A.model'], complist = '', nterms = 1)

print " >>>>gaintable solutions (selfcal2.Gp)"
gaincal(vis =originalms,caltable='Red-A5.Gp',field = '',spw ='', solint='360s', minsnr=3.0, selectdata=True, gaintype='G', calmode='p', refant=refantenna, solnorm=False, append=False, parang=True)

print ">>>>Applying calibration"
applycal(vis = originalms,field = '',spw ='', gaintable = ['Red-A5.Gp'], gainfield = [''],interp=['nearest'], calwt=False,applymode='calflagstrict',parang=True)

#Fifth selfcal cycle
print ">>>>First selfcal cycle<<<<"
default('clean')
clean(vis = originalms, imagename='A222-A223_SC_5_red_A', field = '', phasecenter = [''],  imsize=2048, gridmode='widefield', threshold = '0.8mJy', interactive = False, mask=['A222-A223-Pybdsm-clean.mask'], wprojplanes=256, multiscale=[0,3,6,9,12],  mode='mfs', nterms=1, smallscalebias = 0.9, niter = 1000000, cell='6.5arcsec', stokes='I', weighting='briggs', robust=0.0, uvtaper=False,outertaper=[''],usescratch=False)

# 6th Selfcal
clearcal(vis = originalms)

print " >>>>FT task over average data (all sources)"
default('ft')
ft(vis = originalms,field = '',spw ='', usescratch = False, incremental = False,  model=['A222-A223_SC_5_red_A.model'], complist = '', nterms = 1)

print " >>>>gaintable solutions (selfcal2.Gp)"
gaincal(vis =originalms,caltable='Red-A6.Gp',field = '',spw ='', solint='120s', minsnr=3.0, selectdata=True, gaintype='G', calmode='p', refant=refantenna, solnorm=False, append=False, parang=True)

print ">>>>Applying calibration"
applycal(vis = originalms,field = '',spw ='', gaintable = ['Red-A6.Gp'], gainfield = [''],interp=['nearest'], calwt=False,applymode='calflagstrict',parang=True)

#Sixth selfcal cycle
print ">>>>First selfcal cycle<<<<"
default('clean')
clean(vis = originalms, imagename='A222-A223_SC_6_red_A', field = '', phasecenter = [''],  imsize=2048, gridmode='widefield', threshold = '0.8mJy', interactive = False, mask=['A222-A223-Pybdsm-clean.mask'], wprojplanes=256, multiscale=[0,3,6,9,12],  mode='mfs', nterms=1, smallscalebias = 0.9, niter = 1000000, cell='6.5arcsec', stokes='I', weighting='briggs', robust=0.0, uvtaper=False,outertaper=[''],usescratch=False)

# 7th Selfcal
clearcal(vis = originalms)

print " >>>>FT task over average data (all sources)"
default('ft')
ft(vis = originalms,field = '',spw ='', usescratch = False, incremental = False,  model=['A222-A223_SC_6_red_A.model'], complist = '', nterms = 1)

print " >>>>gaintable solutions (selfcal2.Gp)"
gaincal(vis =originalms,caltable='Red-A7.Gp',field = '',spw ='', solint='60s', minsnr=3.0, selectdata=True, gaintype='G', calmode='p', refant=refantenna, solnorm=False, append=False, parang=True)

print ">>>>Applying calibration"
applycal(vis = originalms,field = '',spw ='', gaintable = ['Red-A7.Gp'], gainfield = [''],interp=['nearest'], calwt=False,applymode='calflagstrict',parang=True)

#Seventh selfcal cycle
print ">>>>First selfcal cycle<<<<"
default('clean')
clean(vis = originalms, imagename='A222-A223_SC_7_red_A', field = '', phasecenter = [''],  imsize=2048, gridmode='widefield', threshold = '0.8mJy', interactive = False, mask=['A222-A223-Pybdsm-clean.mask'], wprojplanes=256, multiscale=[0,3,6,9,12],  mode='mfs', nterms=1, smallscalebias = 0.9, niter = 1000000, cell='6.5arcsec', stokes='I', weighting='briggs', robust=0.0, uvtaper=False,outertaper=[''],usescratch=False)

#8th Selfcal
clearcal(vis = originalms)

print " >>>>FT task over average data (all sources)"
default('ft')
ft(vis = originalms,field = '',spw ='', usescratch = False, incremental = False,  model=['A222-A223_SC_7_red_A.model'], complist = '', nterms = 1)

print " >>>>gaintable solutions (selfcal2.Gp)"
gaincal(vis =originalms,caltable='Red-A8.Gp',field = '',spw ='', solint='30s', minsnr=3.0, selectdata=True, gaintype='G', calmode='p', refant=refantenna, solnorm=False, append=False, parang=True)

print ">>>>Applying calibration"
applycal(vis = originalms,field = '',spw ='', gaintable = ['Red-A8.Gp'], gainfield = [''],interp=['nearest'], calwt=False,applymode='calflagstrict',parang=True)

#Eighth selfcal cycle
print ">>>>First selfcal cycle<<<<"
default('clean')
clean(vis = originalms, imagename='A222-A223_SC_8_red_A', field = '', phasecenter = [''],  imsize=2048, gridmode='widefield', threshold = '0.8mJy', interactive = False, mask=['A222-A223-Pybdsm-clean.mask'], wprojplanes=256, multiscale=[0,3,6,9,12],  mode='mfs', nterms=1, smallscalebias = 0.9, niter = 1000000, cell='6.5arcsec', stokes='I', weighting='briggs', robust=0.0, uvtaper=False,outertaper=[''],usescratch=False)

"""


#  Cleaning process used usescratch= True, so, is not necessary apply FT TASK
# FT task

print(">>>>FT task over Split1 MS")
default("ft")
ft(
    vis=originalms,
    field="",
    spw="",
    usescratch=True,
    incremental=False,
    model=["A222-A223_SC_8_red_A.model"],
    complist="",
    nterms=1,
)


"""
# casatoolkit

tb.open(originalms,nomodify=False)



data1 = tb.getcol('MODEL_DATA')

print data1.shape

data2 = tb.putcol( data1, 'CORRECTED_DATA')

print data2.shape
"""


# Subtraction

# (Replace Corrected-data with Corrected-model)
print(" Subtracting Original MS")
default("uvsub")
uvsub(vis=originalms, reverse=False)


print("'2nd cleaning in process - Taper = True")
clean(
    vis=originalms,
    imagename="A222-A223_red_B",
    field="",
    phasecenter=[""],
    imsize=512,
    gridmode="widefield",
    threshold="0.8mJy",
    interactive=False,
    mask=["A222-A223-Pybdsm-clean.mask"],
    wprojplanes=256,
    multiscale=[],
    mode="mfs",
    nterms=1,
    smallscalebias=0.9,
    niter=60000,
    cell="6.5arcsec",
    stokes="I",
    weighting="briggs",
    robust=0.0,
    uvtaper=True,
    outertaper=["74arcsec"],
    usescratch=True,
)
