import numpy as np

import sys

splitms = ''
refantenna = '1'



###########################################################################
######################1st SOURCE ANALYSIS##################################
#print '>>>>Reseting calibration in avg data...' 
#clearcal(vis = originalms,field = '')
'''
#Primary beam correction

from recipes import makepb 
makepb.makePB(vis=originalms,field='', imtemplate='cluster.im.image', outimage='AMI.pb', pblimit=0.2)
'''
# in casa:
# Copy your full field mask  
print "Opening the full mask of the target field >>>>>"
ia.open('cluster.im.mask')


#myRgn = just the sources of interest in (Create manually the region "crtf" file)
myRGN=rg.fromtextfile(filename='src_rgn.crtf',shape=ia.shape(),csys=ia.coordsys().torecord())
print "Setting the pixels in region >>>>>"
ia.set( pixels = 0, region = myRGN )
ia.close()


#immath ( model, new mask)
# cluster.im.mask = all sources but the problematic source mask in case of selfcal

print " CASA immath in action..."

immath(imagename = [  'cluster.im.mask', 'cluster.im.model'], mode = 'evalexpr',  expr = 'IM0*IM1', varnames = '', outfile = 'SZ.model', mask = '', region = '', box = '', chans = '', stokes = '')



#FT task
print ">>>>FT task over Original MS"
default('ft')
ft(vis = splitms,field = '',spw ='', usescratch = True, incremental = False,  model='SZ.model')

#UVSUB task

print " Subtracting Original MS"
default('uvsub')
uvsub(vis = splitms, reverse = False)


#new image check
#print ">>>>Preparing the NEW SKY MODEL for checking. make sure the unwelcome source was subtracted! "
# unwelcome src phasecenter = ['J2000 01h57m41.122 -10d43m25.955']



clean(vis = splitlms, imagename='cluster__subtracted', field = '', phasecenter = [''],  imsize=512, gridmode='widefield', threshold = '0.0mJy', interactive = True, mask=[''], wprojplanes=256, multiscale=[],  mode='mfs', nterms=1, niter = 100, cell='4.5arcsec', stokes='I', weighting='natural', robust=0.0, uvtaper=True,outertaper=[''],usescratch=False)


