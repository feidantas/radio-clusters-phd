import os,sys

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



clearcal(vis = '14B-248__J0065_testmodel.MS')
import os,sys


# -------------------------------------------------------------------
# -------MODEL DATA CONTAMINATION------------------------------------





#the component list model into the
#MODEL_DATA column of your
#measurement set.


# overwrite any existing component list file:
os.system('rm -rf J0006_nvss.cl')

# clear any existing component list details
# from memory:
cl.done()

# define a component - you should add one of these for each source you want to
# include:
direction='J2000 00h59m05.481s +00d06m51.945s'
cl.addcomponent(dir=direction, flux=2.0949, fluxunit='Jy', freq='1.4GHz',shape='point', spectrumtype = 'constant')

direction='J2000 00h57m34.019s -01d23m03.175s'
cl.addcomponent(dir=direction, flux=1.7785, fluxunit='Jy', freq='1.4GHz',shape='point', spectrumtype = 'constant')


# write a component list file:
cl.rename('J0006_nvss.cl')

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

gaincal( vis = '14B-248__spw5_model.MS',\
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

applycal( vis = '14B-248__spw5_model.MS',\
         field = '1',\
         spw = '',\
         scan = '',\
         docallib = False,\
         gaintable=['K0','B0','F0'],\
         gainfield=['0','0','1'],\
         interp=['nearest','nearest','linear'])

#-----------------------------------------------------
#------------CLEANING---------------------------------

os.system("rm -rf J0065-spw5_modeltest1*  \n")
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
