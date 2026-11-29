#!/usr/bin/env python

import sys, os
import numpy as np
import pylab as pl
from conversions_fd import *




Flagged=True


#-----------------------------------------------------
#------------------FLAGGING---------------------------


if not flagged:

flagdata(vis = '14B-248__spw5_model.MS',\
         mode = 'rflag',\
         field = '0',\
         scan = '2',\
         combinescans = False,\
         datacolumn = 'DATA',\
         action = 'apply',\
         display = 'data')


plotms(vis = '14B-248__spw5_model.MS',\
       xaxis = 'freq',\
       yaxis = 'amp',\
       selectdata = True,\
       field = '0',\
       scan = '2',\
       showgui = True)


#-----------------------------------------------------
#------------INITIAL CALIBRATION----------------------
clearcal(vis = '14B-248__spw5_model.MS')

os.system("rm -rf K0 B0 G0 F0  \n")

setjy(vis = '14B-248__spw5_model.MS',\
      field = '0',\
      selectdata = True,\
      scan = '2',\
      standard = 'Scaife-Heald 2012')



gaincal( vis = '14B-248__spw5_model.MS',\
        caltable = 'K0',\
        field = '0',\
        spw = '',\
        scan ='2',\
        solint = 'inf',\
        refant = 'ea22',\
        gaintype = 'K',\
        calmode = 'ap',\
        gaintable=[''],\
        gainfield = [''],\
        interp = [''],\
        append=False)

bandpass( vis = '14B-248__spw5_model.MS',\
         caltable = 'B0',\
         field = '0',\
         spw = '',\
         scan ='2',\
         solint = 'inf',\
         refant = 'ea22',\
         gaintype = 'B',\
         calmode = 'ap',\
         gaintable=['K0'],\
         gainfield = ['0'],\
         interp = ['nearest'],\
         append=False)

gaincal( vis = '14B-248__spw5_model.MS',\
        caltable = 'G0',\
        field = '0',\
        spw = '',\
        scan ='2',\
        solint = '120s',\
        refant = 'ea22',\
        gaintype = 'G',\
        calmode = 'ap',\
        gaintable=['K0','B0'],\
        gainfield = ['0','0'],\
        interp = ['nearest','nearest'],\
        append=False)

applycal(vis = '14B-248__spw5_model.MS',\
         field = '0',\
         spw = '',\
         scan = '',\
         docallib = False,\
         gaintable=['K0','B0','G0'],\
         gainfield=['0','0','0'],\
         interp=['nearest','nearest','linear'])


flagdata(vis = '14B-248__spw5_model.MS',\
         mode = 'rflag',\
         field = '0',\
         scan = '2',\
         combinescans = False,\
         datacolumn = 'CORRECTED',\
         action = 'apply',\
         display = 'data')


plotms(vis = '14B-248__spw5_model.MS',\
       xaxis = 'freq',\
       yaxis = 'amp',\
       ydatacolumn = 'corrected',\
       selectdata = True,\
       field = '0',\
       scan = '2',\
       showgui = True)

os.system("rm -rf K0 B0 G0 F0  \n")
clearcal(vis = '14B-248__spw5_model.MS')


setjy(vis = '14B-248__spw5_model.MS',\
      field = '0',\
      selectdata = True,\
      scan = '2',\
      standard = 'Scaife-Heald 2012')



gaincal( vis = '14B-248__spw5_model.MS',\
        caltable = 'K0',\
        field = '0',\
        spw = '',\
        scan ='2',\
        solint = 'inf',\
        refant = 'ea22',\
        gaintype = 'K',\
        calmode = 'ap',\
        gaintable=[''],\
        gainfield = [''],\
        interp = [''],\
        append=False)

bandpass( vis = '14B-248__spw5_model.MS',\
         caltable = 'B0',\
         field = '0',\
         spw = '',\
         scan ='2',\
         solint = 'inf',\
         refant = 'ea22',\
         gaintype = 'B',\
         calmode = 'ap',\
         gaintable=['K0'],\
         gainfield = ['0'],\
         interp = ['nearest'],\
         append=False)

gaincal( vis = '14B-248__spw5_model.MS',\
        caltable = 'G0',\
        field = '0',\
        spw = '',\
        scan ='2',\
        solint = '120s',\
        refant = 'ea22',\
        gaintype = 'G',\
        calmode = 'ap',\
        gaintable=['K0','B0'],\
        gainfield = ['0','0'],\
        interp = ['nearest','nearest'],\
        append=False)

applycal(vis = '14B-248__spw5_model.MS',\
         field = '0',\
         spw = '',\
         scan = '',\
         docallib = False,\
         gaintable=['K0','B0','G0'],\
         gainfield=['0','0','0'],\
         interp=['nearest','nearest','linear'])



# -------------------------------------------------------------------
# -------SECONDARY CALIBRATOR----------------------------------------




clearcal(vis = '14B-248__J0065_testmodel.MS')


rms = float(raw_input('What is the rms? [Jy]'))

ia.open('J0065_modeltest1-spw5.model')
ia.summary()
dt = ia.getregion()

# show the dimensions of the data cube
print dt.shape

dt1 = dt[:,:,0,0]
dt1.shape
n_ra = dt1.shape[0]
n_dec= dt1.shape[1]

comps=[]
for i in range(0,n_ra):
    for j in range(0,n_dec):
        
        pixelvalue = dt1[i,j]
            if (pixelvalue > 10.*rms):
                pixelpos = ia.toworld([i,j,0,0,0,0], 'n')
                    ra = pixelpos['numeric'][0]
                        dec= pixelpos['numeric'][1]
                        flux= pixelvalue
                        freq=pixelpos['numeric'][3]
                        
                        comps.append((i,j,ra,dec, flux, freq))




comps=np.array(comps)
n_comp = comps.shape[0]

# We can extract each of the different columns:

def plotstuff(comps):
    print comps
    p = comps[:,4]
    print p
    
    #Plot cumulative distribution
    ax=pl.subplot(111)
    pl.hist(p, bins=30, range=[-0.5, 50], normed=True, color='g',cumulative=True)
    x_plot = np.linspace(0, 20, 1000)
    pl.xticks(fontsize=15)
    pl.xlabel("$N_{comp}$",fontsize=20)
    pl.yticks(fontsize=15)
    pl.ylabel("S [Jy]",fontsize=20)
    pl.title("J0059+0006-EVLA",fontsize=20)
    pl.show()


plotstuff(comps)

# -------------------------------------------------------------------
# -------COMPONENT LIST----------------------------------------------


# overwrite any existing component list file:
os.system('rm -rf J0059_0006_evla.cl')

# clear any existing component list details
# from memory:
cl.done()

# define a component - you should add one of these for each source you want to
# include:
for i in range(0,n_comp):
    
    # convert from radians to J2000:
    ra = rad2ra(comps[i,2])
        if (ra[0]<10):
            ra_h = '0'+str(ra[0])+'h'
        else:
            ra_h = str(ra[0])+'h'
        
        if (ra[1]<10):
            ra_m = '0'+str(ra[1])+'m'
        else:
            ra_m = str(ra[1])+'m'
        
        if (ra[2]<10):
            ra_s = '0'+str(ra[2])+'s'
        else:
            ra_s = str(ra[2])+'s'
        
        ra_j2000 = ra_h+ra_m+ra_s
        
        dec= rad2dec(comps[i,3])
        if (dec[1]<10):
            dec_d = '0'+str(dec[1])+'d'
        else:
            dec_d = str(dec[1])+'d'
        
        if (dec[2]<10):
            dec_m = '0'+str(dec[2])+'m'
        else:
            dec_m = str(dec[2])+'m'
        
        if (dec[3]<10):
            dec_s = '0'+str(dec[3])+'s'
        else:
            dec_s = str(dec[3])+'s'
        
        if (dec[0]==False):
            dec_sign='+'
        else:
            dec_sign='-'

        dec_j2000 = dec_sign+dec_d+dec_m+dec_s
        
        
        direction='J2000 '+ra_j2000+' '+dec_j2000

        # add the component in to your .cl file:
    cl.addcomponent(dir=direction, flux=comps[i,4], fluxunit='Jy', freq=str(comps[i,5])+'Hz',shape='point', spectrumtype = 'constant')


# write a component list file:
cl.rename('J0059_0006_evla.cl')


# close everything down:
cl.done()
# ------------------------------------------------------------------

#use the ft() task in casapy to transform
#the component list model into the
#MODEL_DATA column of your
#measurement set.

ft(vis = '14B-248__spw5_model.MS',\
   field = '1',\
   spw = '',\
   model = '',\
   nterms = 1,\
   complist = 'J0065_nvss.cl',\
   incremental = False,\
   usescratch = True)

gaincal(vis = '14B-248__spw5_model.MS',\
        caltable = 'G0',\
        field = '1',\
        spw = '',\
        scan ='',\
        solint = '120s',\
        refant = 'ea22',\
        gaintype = 'G',\
        calmode = 'ap',\
        gaintable=['K0','B0'],\
        gainfield = ['0','0'],\
        interp = ['nearest','nearest'],\
        append=True)

fluxscale(vis = '14B-248__spw5_model.MS',\
          caltable = 'G0',\
          fluxtable = 'F0',\
          reference = ['0'],\
          transfer = ['1'],\
          append = True,\
          antenna = '',\
          display = [])

applycal(vis = '14B-248__spw5_model.MS',\
         field = '1',\
         spw = '',\
         scan = '',\
         docallib = False,\
         gaintable=['K0','B0','F0'],\
         gainfield=['0','0','1'],\
         interp=['nearest','nearest','linear'])

#-----------------------------------------------------
#------------CLEANING---------------------------------

os.system("rm -rf J0065-spw5_modeltest2*  \n")
clean( vis = '14B-248__spw5_model.MS',\
      imagename = 'J0065-spw5_modeltest2',\
      field = '1',\
      spw = '',\
      selectdata = True,\
      uvrange = '>100lambda',\
      scan = '',\
      mode = 'mfs',\
      gridmode = 'widefield',\
      wprojplanes = 124,\
      niter = 300,\	
      imagermode = 'csclean',\
      muliscale = [0],\
      interactive = False,\
      imsize = [2048, 2048],\
      cell  = ['10.0arcsec'])



#-----------------------------------------------------
#------------------FLAGGING TARGET--------------------


if not flagged:

flagdata(vis = '14B-248__spw5_model.MS',\
         mode = 'rflag',\
         field = '2',\
         scan = '',\
         combinescans = False,\
         datacolumn = 'DATA',\
         action = 'apply',\
         display = 'data')

flagdata(vis = '14B-248__spw5_model.MS',\
         mode = 'rflag',\
         field = '2',\
         scan = '',\
         combinescans = False,\
         datacolumn = 'DATA',\
         action = 'apply',\
         display = 'data')


plotms(vis = '14B-248__spw5_model.MS',\
       xaxis = 'freq',\
       yaxis = 'amp',\
       ydatacolumn = '',\
       selectdata = True,\
       field = '2',\
       scan = '',\
       showgui = True)


#-----------------------------------------------------
#------------SOLUTIONS--------------------------------




applycal(vis = '14B-248__spw5_model.MS',\
         field = '2',\
         spw = '',\
         scan = '',\
         docallib = False,\
         gaintable=['K0','B0','F0'],\
         gainfield=['0','0','1'],\
         interp=['nearest','nearest','linear'])



plotms(vis = '14B-248__spw5_model.MS',\
       xaxis = 'freq',\
       yaxis = 'amp',\
       ydatacolumn = 'corrected',\
       selectdata = True,\
       field = '2',\
       scan = '',\
       showgui = True)


flagdata(vis = '14B-248__spw5_model.MS',\
         mode = 'rflag',\
         field = '2',\
         scan = '',\
         combinescans = False,\
         datacolumn = 'CORRECTED',\
         action = 'apply',\
         display = 'data')


#-----------------------------------------------------
#------------------SPLIT TARGET-----------------------

split(vis = '14B-248__spw5_model.MS',\
      outputvis = '14B-248__spw5_model-target.MS',\
      datacolumn = 'corrected,\
      field ='2')

# -------------------------------------------------------------------
# -------------CLEANING TARGET---------------------------------------

os.system("rm -rf A222_A223-SPW5-test1*  \n")
clean( vis = '14B-248__spw5_model-target.MS',\
      imagename = 'A222_A223-SPW5-test1',\
      field = '2',\
      spw = '',\
      scan = '',\
      selectdata = True,\
      uvrange = '',\
      mode = 'mfs',\
      gridmode = 'widefield',\
      wprojplanes = 124,\
      niter = 10000,\
      threshold = '0.0mJy',\
      imagermode = 'csclean',\
      multiscale = [],\
      interactive = True,\
      imsize = [2048, 2048],\
      cell   = ['20arcsec'])

# -------------------------------------------------------------------
# -------COMPONENT LIST TARGET FIRST SELF-CAL------------------------

rms = float(raw_input('What is the rms? [Jy]    '))

ia.open('A222_A223-SPW5-test1.model')
ia.summary()
dt = ia.getregion()

# show the dimensions of the data cube
print dt.shape

dt1 = dt[:,:,0,0]
dt1.shape
n_ra = dt1.shape[0]
n_dec= dt1.shape[1]

comps=[]
for i in range(0,n_ra):
    for j in range(0,n_dec):
        
        pixelvalue = dt1[i,j]
            if (pixelvalue > 10.*rms):
                pixelpos = ia.toworld([i,j,0,0,0,0], 'n')
                    ra = pixelpos['numeric'][0]
                        dec= pixelpos['numeric'][1]
                        flux= pixelvalue
                        freq=pixelpos['numeric'][3]
                        
                        comps.append((i,j,ra,dec, flux, freq))




comps=np.array(comps)
n_comp = comps.shape[0]

# We can extract each of the different columns:

def plotstuff(comps):
    print comps
    p = comps[:,4]
    print p
    
    #Plot cumulative distribution
    ax=pl.subplot(111)
    pl.hist(p, bins=30, range=[-0.5, 50], normed=True, color='g',cumulative=True)
    x_plot = np.linspace(0, 20, 1000)
    pl.xticks(fontsize=15)
    pl.xlabel("$N_{comp}$",fontsize=20)
    pl.yticks(fontsize=15)
    pl.ylabel("S [Jy]",fontsize=20)
    pl.title("A222/A223-EVLA",fontsize=20)
    pl.show()


plotstuff(comps)

# -------------------------------------------------------------------
# -------COMPONENT LIST FIRST SELF-CAL-------------------------------


# overwrite any existing component list file:
os.system('rm -rf A222-A223_evla.cl')

# clear any existing component list details
# from memory:
cl.done()

# define a component - you should add one of these for each source you want to
# include:
for i in range(0,n_comp):
    
    # convert from radians to J2000:
    ra = rad2ra(comps[i,2])
        if (ra[0]<10):
            ra_h = '0'+str(ra[0])+'h'
        else:
            ra_h = str(ra[0])+'h'
        
        if (ra[1]<10):
            ra_m = '0'+str(ra[1])+'m'
        else:
            ra_m = str(ra[1])+'m'
        
        if (ra[2]<10):
            ra_s = '0'+str(ra[2])+'s'
        else:
            ra_s = str(ra[2])+'s'
        
        ra_j2000 = ra_h+ra_m+ra_s
        
        dec= rad2dec(comps[i,3])
        if (dec[1]<10):
            dec_d = '0'+str(dec[1])+'d'
        else:
            dec_d = str(dec[1])+'d'
        
        if (dec[2]<10):
            dec_m = '0'+str(dec[2])+'m'
        else:
            dec_m = str(dec[2])+'m'
        
        if (dec[3]<10):
            dec_s = '0'+str(dec[3])+'s'
        else:
            dec_s = str(dec[3])+'s'
        
        if (dec[0]==False):
            dec_sign='+'
        else:
            dec_sign='-'
        
        dec_j2000 = dec_sign+dec_d+dec_m+dec_s
        
        
        direction='J2000 '+ra_j2000+' '+dec_j2000
    
    # add the component in to your .cl file:
    cl.addcomponent(dir=direction, flux=comps[i,4], fluxunit='Jy', freq=str(comps[i,5])+'Hz',shape='point', spectrumtype = 'constant')


# write a component list file:
cl.rename('A222-A223_evla.cl')


# close everything down:
cl.done()
# ------------------------------------------------------------------








# -------------------------------------------------------------------
# -------FIRST TARGET SELF-CAL---------------------------------------
clearcal(vis = '14B-248__spw5_model-target.MS',\
         field = '2')

ft(vis = '14B-248__spw5_model-target.MS',\
   field = '2',\
   spw = '',\
   model = '',\
   nterms = 1,\
   complist = 'A222-A223_evla.cl',\
   incremental = False,\
   usescratch = True)


gaincal(vis = '14B-248__spw5_model-target.MS',\
        caltable = 'G1',\
        field = '2',\
        spw = '',\
        scan ='',\
        solint = '120s',\
        refant = 'ea22',\
        gaintype = 'G',\
        calmode = 'p',\
        gaintable=['K0', 'B0','F0'],\
        gainfield = ['0','0','1'],\
        interp = ['nearest','nearest','linear'],\
        append= True)



applycal(vis = '14B-248__spw5_model-target.MS',\
         field = '2',\
         spw = '',\
         scan = '',\
         docallib = False,\
         gaintable=['K0','B0','G-1'],\
         gainfield=['0','0','2'],\
         interp=['nearest','nearest','linear'])



# -------------------------------------------------------------------
# --------FIRST CLEANING SELF-CAL TARGET-----------------------------

os.system("rm -rf A222_A223-SPW5selfcal-test2*  \n")
clean( vis = '14B-248__spw5_model-target.MS',\
      imagename = 'A222_A223-SPW5selfcal-test2',\
      field = '',\
      spw = '',\
      scan = '',\
      selectdata = True,\
      uvrange = '',\
      mode = 'mfs',\
      gridmode = 'widefield',\
      wprojplanes = 124,\
      niter = 10000,\
      threshold = '30.0mJy',\
      imagermode = 'csclean',\
      multiscale = [],\
      interactive = False,\
      mask = ['A222_A223-SPW5selfcal-test20.mask'],\
      imsize = [2048, 2048],\
      cell   = ['20arcsec'])



# -------------------------------------------------------------------
# -------COMPONENT LIST SECOND SELF-CAL------------------------------

rms = float(raw_input('What is the rms? [Jy]    '))

ia.open('A222_A223-SPW5selfcal-test2.model')
ia.summary()
dt = ia.getregion()

# show the dimensions of the data cube
print dt.shape

dt1 = dt[:,:,0,0]
dt1.shape
n_ra = dt1.shape[0]
n_dec= dt1.shape[1]

comps=[]
for i in range(0,n_ra):
    for j in range(0,n_dec):
        
        pixelvalue = dt1[i,j]
            if (pixelvalue > 10.*rms):
                pixelpos = ia.toworld([i,j,0,0,0,0], 'n')
                    ra = pixelpos['numeric'][0]
                        dec= pixelpos['numeric'][1]
                        flux= pixelvalue
                        freq=pixelpos['numeric'][3]
                        
                        comps.append((i,j,ra,dec, flux, freq))




comps=np.array(comps)
n_comp = comps.shape[0]

# We can extract each of the different columns:

def plotstuff(comps):
    print comps
    p = comps[:,4]
    print p
    
    #Plot cumulative distribution
    ax=pl.subplot(111)
    pl.hist(p, bins=30, range=[-0.5, 50], normed=True, color='g',cumulative=True)
    x_plot = np.linspace(0, 20, 1000)
    pl.xticks(fontsize=15)
    pl.xlabel("$N_{comp}$",fontsize=20)
    pl.yticks(fontsize=15)
    pl.ylabel("S [Jy]",fontsize=20)
    pl.title("A222/A223-EVLA",fontsize=20)
    pl.show()


plotstuff(comps)

# -------------------------------------------------------------------
# -------COMPONENT LIST SECOND SELF-CAL------------------------------


# overwrite any existing component list file:
os.system('rm -rf A222-A223_evla.cl')

# clear any existing component list details
# from memory:
cl.done()

# define a component - you should add one of these for each source you want to
# include:
for i in range(0,n_comp):
    
    # convert from radians to J2000:
    ra = rad2ra(comps[i,2])
        if (ra[0]<10):
            ra_h = '0'+str(ra[0])+'h'
        else:
            ra_h = str(ra[0])+'h'
        
        if (ra[1]<10):
            ra_m = '0'+str(ra[1])+'m'
        else:
            ra_m = str(ra[1])+'m'
        
        if (ra[2]<10):
            ra_s = '0'+str(ra[2])+'s'
        else:
            ra_s = str(ra[2])+'s'
        
        ra_j2000 = ra_h+ra_m+ra_s
        
        dec= rad2dec(comps[i,3])
        if (dec[1]<10):
            dec_d = '0'+str(dec[1])+'d'
        else:
            dec_d = str(dec[1])+'d'
        
        if (dec[2]<10):
            dec_m = '0'+str(dec[2])+'m'
        else:
            dec_m = str(dec[2])+'m'
        
        if (dec[3]<10):
            dec_s = '0'+str(dec[3])+'s'
        else:
            dec_s = str(dec[3])+'s'
        
        if (dec[0]==False):
            dec_sign='+'
        else:
            dec_sign='-'
        
        dec_j2000 = dec_sign+dec_d+dec_m+dec_s
        
        
        direction='J2000 '+ra_j2000+' '+dec_j2000
    
    # add the component in to your .cl file:
    cl.addcomponent(dir=direction, flux=comps[i,4], fluxunit='Jy', freq=str(comps[i,5])+'Hz',shape='point', spectrumtype = 'constant')


# write a component list file:
cl.rename('A222-A223_evla.cl')


# close everything down:
cl.done()
# ------------------------------------------------------------------



# -------------------------------------------------------------------
# -------SECOND TARGET SELF-CAL--------------------------------------

clearcal(vis = '14B-248__spw5_model-target.MS',\
         field = '')

ft(vis = '14B-248__spw5_model-target.MS',\
   field = '2',\
   spw = '',\
   model = '',\
   nterms = 1,\
   complist = 'A222-A223_evla.cl',\
   incremental = False,\
   usescratch = True)


gaincal(vis = '14B-248__spw5_model-target.MS',\
        caltable = 'G2',\
        field = '2',\
        spw = '',\
        scan ='',\
        solint = '120s',\
        refant = 'ea22',\
        gaintype = 'G',\
        calmode = 'p',\
        gaintable=['K0','B0','F0'],\
        gainfield=['0','0','1'],\
        interp=['nearest','nearest','linear'],\
        append= True)
    


applycal(vis = '14B-248__spw5_model-target.MS',\
         field = '2',\
         spw = '',\
         scan = '',\
         docallib = False,\
         gaintable=['K0','B0','F0','G2'],\
         gainfield=['0','0','1','2'],\
         interp=['nearest','nearest','linear','linear'])



# -------------------------------------------------------------------
# -------SECOND CLEANING SELF-CAL TARGET-----------------------------

os.system("rm -rf A222_A223-SPW5selfcal-test3*  \n")
clean( vis = '14B-248__spw5_model-target.MS',\
      imagename = 'A222_A223-SPW5selfcal-test3',\
      field = '',\
      spw = '',\
      scan = '',\
      selectdata = True,\
      uvrange = '',\
      mode = 'mfs',\
      gridmode = 'widefield',\
      wprojplanes = 124,\
      niter = 10000,\
      threshold = '18.0mJy',\
      imagermode = 'csclean',\
      multiscale = [],\
      interactive = False,\
      imsize = [2048, 2048],\
      cell   = ['20arcsec'])



