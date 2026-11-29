

#!/usr/bin/env python


import sys, os

import numpy as np

import pylab as pl

from conversions_fd import *



#-----------------------------------------------------

#------------------IMPORTEVLA-------------------------


importevla(asdm = '14B-248.sb29640301.eb29817942.56943.17490239583',\
           
           vis = '14B-248-EVLA.MS')

#-----------------------------------------------------

#------------------HANNING----------------------------

mstransform(vis = '14B-248-EVLA.MS',\
            
            outputvis = '14B-248-EVLA_Hanning.MS',/
            
            field = '',/
            
            hanning = True)



#-----------------------------------------------------

#------------------LISTOBS----------------------------

listobs(vis ='14B-248.MS')


plotms(vis = '14B-248.MS',\
       
       xaxis = 'freq',\
       
       yaxis = 'amp',\
       
       selectdata = True,\
       
       field = '0',\
       
       scan = '2',\
       
       showgui = True)


#-----------------------------------------------------

#------------------FLAGGING---------------------------


Flagged=True

if not flagged:


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '0',\
         
         spw = '2,9',\
         
         scan = '2',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '0',\
         
         antenna = 'ea26'
         
         spw = '',\
         
         scan = '2',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '0',\
         
         spw = '14:28',\
         
         scan = '2',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')



flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '0',\
         
         spw = '15:1~2',\
         
         scan = '2',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '0',\
         
         spw = '3:58',\
         
         scan = '2',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '0',\
         
         spw = '3:80~84',\
         
         scan = '2',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '0',\
         
         spw = '8:106',\
         
         scan = '2',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')

flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '0',\
         
         spw = '14:2',\
         
         scan = '2',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'rflag',\
         
         field = '0',\
         
         spw = '',\
         
         scan = '2',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'rflag',\
         
         field = '0',\
         
         spw = '',\
         
         scan = '2',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')


plotms(vis = '14B-248_Hanning.MS',\
       
       xaxis = 'freq',\
       
       yaxis = 'amp',\
       
       selectdata = True,\
       
       field = '0',\
       
       scan = '2',\
       
       showgui = True)



#-----------------------------------------------------

#------------INITIAL CALIBRATION----------------------

clearcal(vis = '14B-248_Hanning.MS')


os.system("rm -rf K0 B0 G0 F0  \n")


setjy(vis = '14B-248_Hanning.MS',\
      
      field = '0',\
      
      selectdata = True,\
      
      scan = '2',\
      
      standard = 'Scaife-Heald 2012')




gaincal( vis = '14B-248_Hanning.MS',\
        
        caltable = 'K0',\
        
        field = '0',\
        
        spw = '',\
        
        scan ='2',\
        
        solint = 'inf',\
        
        refant = 'ea28',\
        
        gaintype = 'K',\
        
        calmode = 'ap',\
        
        gaintable=[''],\
        
        gainfield = [''],\
        
        interp = [''],\
        
        append=False)


bandpass( vis = '14B-248_Hanning.MS',\
         
         caltable = 'B0',\
         
         field = '0',\
         
         spw = '',\
         
         scan ='2',\
         
         solint = 'inf',\
         
         refant = 'ea28',\
         
         gaintype = 'B',\
         
         calmode = 'ap',\
         
         gaintable=['K0'],\
         
         gainfield = ['0'],\
         
         interp = ['nearest'],\
         
         append=False)



gaincal( vis = '14B-248_Hanning.MS',\
        
        caltable = 'G0',\
        
        field = '0',\
        
        spw = '',\
        
        scan ='2',\
        
        solint = 'int',\
        
        refant = 'ea28',\
        
        gaintype = 'G',\
        
        calmode = 'ap',\
        
        gaintable=['K0','B0'],\
        
        gainfield = ['0','0'],\
        
        interp = ['nearest','nearest'],\
        
        append=False)



applycal(vis = '14B-248_Hanning.MS',\
         
         field = '0',\
         
         spw = '',\
         
         scan = '2',\
         
         docallib = False,\
         
         gaintable=['K0','B0','G0'],\
         
         gainfield=['0','0','0'],\
         
         interp=['nearest','nearest','linear'])






flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'rflag',\
         
         field = '0',\
         
         spw = '',\
         
         scan = '2',\
         
         combinescans = False,\
         
         datacolumn = 'CORRECTED',\
         
         action = 'apply',\
         
         display = 'data')




plotms(vis = '14B-248_Hanning.MS',\
       
       xaxis = 'freq',\
       
       yaxis = 'amp',\
       
       ydatacolumn = 'corrected',\
       
       selectdata = True,\
       
       field = '0',\
       
       scan = '2',\
       
       showgui = True)

#flagdata_11


#-----------------------------------------------------

#------------INITIAL RE-CALIBRATION-------------------



os.system('rm -rf K0 B0 G0')



clearcal(vis = '14B-248_Hanning.MS',\
         
         field = '0')




setjy(vis = '14B-248_Hanning.MS',\
      
      field = '0',\
      
      selectdata = True,\
      
      scan = '2',\
      
      standard = 'Scaife-Heald 2012')




gaincal( vis = '14B-248_Hanning.MS',\
        
        caltable = 'K0',\
        
        field = '0',\
        
        spw = '',\
        
        scan ='2',\
        
        solint = 'inf',\
        
        refant = 'ea28',\
        
        gaintype = 'K',\
        
        calmode = 'ap',\
        
        gaintable=[''],\
        
        gainfield = [''],\
        
        interp = [''],\
        
        append=False)


bandpass( vis = '14B-248_Hanning.MS',\
         
         caltable = 'B0',\
         
         field = '0',\
         
         spw = '',\
         
         scan ='2',\
         
         solint = 'inf',\
         
         refant = 'ea28',\
         
         gaintype = 'B',\
         
         calmode = 'ap',\
         
         gaintable=['K0'],\
         
         gainfield = ['0'],\
         
         interp = ['nearest'],\
         
         append=False)



gaincal( vis = '14B-248_Hanning.MS',\
        
        caltable = 'G0',\
        
        field = '0',\
        
        spw = '',\
        
        scan ='2',\
        
        solint = 'int',\
        
        refant = 'ea28',\
        
        gaintype = 'G',\
        
        calmode = 'ap',\
        
        gaintable=['K0','B0'],\
        
        gainfield = ['0','0'],\
        
        interp = ['nearest','nearest'],\
        
        append=False)



applycal(vis = '14B-248_Hanning.MS',\
         
         field = '0',\
         
         spw = '',\
         
         scan = '2',\
         
         docallib = False,\
         
         gaintable=['K0','B0','G0'],\
         
         gainfield=['0','0','0'],\
         
         interp=['nearest','nearest','linear'])



#------------PRIMARY CALIBRATOR-----------------------

#----------------CLEANING-----------------------------



os.system("rm -rf 3C48-test1*  \n")

clean( vis = '14B-248_Hanning.MS',\
      
      imagename = 'EVLA-3C48',\
      
      field = '0',\
      
      spw = '',\
      
      selectdata = True,\
      
      uvrange = '',\
      
      scan = '2',\
      
      mode = 'mfs',\
      
      gridmode = 'widefield',\
      
      wprojplanes = 124,\
      
      niter = 10000,\
      
      threshold = '2.0mJy/beam',\
      
      imagermode = 'csclean',\
      
      muliscale = [],\
      
      interactive = False,\
      
      imsize = [2048],\
      
      cell  = ['20arcsec'])





# -------SECONDARY CALIBRATOR----------------------------------------

# -------COMPONENT LIST----------------------------------------------



# overwrite any existing component list file:

os.system('rm -rf J0065_NVSS.cl')


# clear any existing component list details

# from memory:

cl.done()



# define a component - you should add one of these for each source you want to

# include:



# add the component in to your .cl file:

direction='J2000 00h59m05.481s +00d06m51.945s'

cl.addcomponent(dir=direction, flux=2.0949, fluxunit='Jy', freq='1.4GHz',shape='point', spectrumtype = 'constant')


direction='J2000 00h57m34.019s -01d23m03.175s'

cl.addcomponent(dir=direction, flux=1.7785, fluxunit='Jy', freq='1.4GHz',shape='point', spectrumtype = 'constant')


# write a component list file:

cl.rename('J0065_NVSS.cl')



# close everything down:

cl.done()

# ------------------------------------------------------------------



flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'rflag',\
         
         field = '1',\
         
         spw = '',\
         
         scan = '',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_12

flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'rflag',\
         
         field = '1',\
         
         spw = '',\
         
         scan = '',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')


#flagdata_25

flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '1',\
         
         spw = '7',\
         
         scan = '',\
         
         antenna = 'ea23','ea03',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')


#flagdata_26


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'rflag',\
         
         field = '1',\
         
         spw = '0,3,7,10,14,15',\
         
         scan = '',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')


# The spws 0,3,7,10,14,15 have severe RFI which calibration can be done only with accurated manual analysis.

flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'rflag',\
         
         field = '1',\
         
         spw = '3',\
         
         scan = '16,18,20,22',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '1',\
         
         spw = '3',\
         
         scan = '',\
         
         antenna = '12&20',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')


#flagdata_30




flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '1',\
         
         spw = '7',\
         
         scan = '20',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_31



flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '1',\
         
         spw = '4',\
         
         scan = '20',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_32


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '1',\
         
         spw = '5',\
         
         scan = '12',\
         
         antenna = '18&20',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')


#flagdata_33


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '1',\
         
         spw = '6',\
         
         scan = '20',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')


#flagdata_34

flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '1',\
         
         spw = '7',\
         
         scan = '20',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_35

flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '1',\
         
         spw = '8',\
         
         scan = '10,12,14,16,18,20,22,24',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_36




flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'rflag',\
         
         field = '1',\
         
         spw = '8',\
         
         scan = '',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_37

flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '1',\
         
         spw = '2,9',\
         
         scan = '',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_38

flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '1',\
         
         spw = '1',\
         
         scan = '10,12,14,16,18,20,22,24',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_39



flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'rflag',\
         
         field = '1',\
         
         spw = '1',\
         
         scan = '',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_40


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '1',\
         
         spw = '11',\
         
         scan = '20',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_41


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '1',\
         
         spw = '14',\
         
         scan = '18,20',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')



#flagdata_42

flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '1',\
         
         spw = '15',\
         
         scan = '18,20',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_43

flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '1',\
         
         spw = '10',\
         
         scan = '18,20',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_45

flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '1',\
         
         spw = '13',\
         
         scan = '20',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_46


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'rflag',\
         
         field = '1',\
         
         spw = '',\
         
         scan = '',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'CORRECTED',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_47


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'rflag',\
         
         field = '1',\
         
         spw = '',\
         
         scan = '',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'CORRECTED',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_48


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '1',\
         
         spw = '8',\
         
         scan = '6',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'CORRECTED',\
         
         action = 'apply',\
         
         display = 'data')


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '1',\
         
         spw = '12',\
         
         scan = '20',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'CORRECTED',\
         
         action = 'apply',\
         
         display = 'data')



flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '1',\
         
         spw = '15',\
         
         scan = '6,8,10,12',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'CORRECTED',\
         
         action = 'apply',\
         
         display = 'data')


#flagdata_49


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '1',\
         
         spw = '1',\
         
         scan = '',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'CORRECTED',\
         
         action = 'apply',\
         
         display = 'data')


#flagdata_51


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'rflag',\
         
         field = '1',\
         
         spw = '',\
         
         scan = '',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'CORRECTED',\
         
         action = 'apply',\
         
         display = 'data')


#flagdata_52






#use the ft() task in casapy to transform

#the component list model into the

#MODEL_DATA column of your

#measurement set.


ft(vis = '14B-248_Hanning.MS',\
   
   field = '1',\
   
   spw = '',\
   
   model = '',\
   
   nterms = 1,\
   
   complist = 'J0006_nvss.cl',\
   
   incremental = False,\
   
   usescratch = True)


gaincal(vis = '14B-248_Hanning.MS',\
        
        caltable = 'G0',\
        
        field = '1',\
        
        spw = '',\
        
        scan ='',\
        
        solint = '120s',\
        
        refant = 'ea28',\
        
        gaintype = 'G',\
        
        calmode = 'ap',\
        
        gaintable=['K0','B0'],\
        
        gainfield = ['0','0'],\
        
        interp = ['nearest','nearest'],\
        
        append=True)



fluxscale(vis = '14B-248_Hanning.MS',\
          
          caltable = 'G0',\
          
          fluxtable = 'F0',\
          
          reference = ['0'],\
          
          transfer = ['1'],\
          
          append = True,\
          
          antenna = '',\
          
          display = [])


applycal(vis = '14B-248_Hanning.MS',\
         
         field = '1',\
         
         spw = '',\
         
         scan = '',\
         
         docallib = False,\
         
         gaintable=['K0','B0','F0'],\
         
         
         gainfield=['0','0','1'],\
         
         interp=['nearest','nearest','linear'])




#-----------------------------------------------------

#------------CLEANING---------------------------------


os.system("rm -rf EVLA-J0065*  \n")

clean( vis = '14B-248_Hanning.MS',\
      
      imagename = 'EVLA-J0065',\
      
      field = '1',\
      
      spw = '',\
      
      selectdata = True,\
      
      uvrange = '',\
      
      scan = '',\
      
      mode = 'mfs',\
      
      gridmode = 'widefield',\
      
      wprojplanes = 124,\
      
      niter = 300,\
      
      threshold = '2.0mJy/beam',\
      
      imagermode = 'csclean',\
      
      muliscale = [],\
      
      interactive = True,\
      
      imsize = [2048, 2048],\
      
      cell  = ['10.0arcsec'])




#-----------------------------------------------------

#------------------FLAGGING TARGET--------------------



if not flagged:


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'rflag',\
         
         field = '2',\
         
         scan = '',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_53

flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'rflag',\
         
         field = '2',\
         
         scan = '',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_54



flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '2',\
         
         spw = '1',\
         
         scan = '17,19,23',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_56

flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'rflag',\
         
         field = '2',\
         
         spw = '8',\
         
         scan = '',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_59

flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '2',\
         
         spw = '2,9',\
         
         scan = '',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_62


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '2',\
         
         spw = '1',\
         
         scan = '21',\
         
         combinescans = False,\
         
         datacolumn = 'DATA',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_63


plotms(vis = '14B-248_Hanning.MS',\
       
       xaxis = 'freq',\
       
       yaxis = 'amp',\
       
       ydatacolumn = '',\
       
       selectdata = True,\
       
       field = '2',\
       
       scan = '',\
       
       showgui = True)









#-----------------------------------------------------

#------------SOLUTIONS--------------------------------





applycal(vis = '14B-248_Hanning.MS',\
         
         field = '2',\
         
         spw = '',\
         
         scan = '',\
         
         docallib = False,\
         
         gaintable=['K0','B0','F0'],\
         
         gainfield=['0','0','1'],\
         
         interp=['nearest','nearest','linear'])




plotms(vis = '14B-248_Hanning.MS',\
       
       xaxis = 'freq',\
       
       yaxis = 'amp',\
       
       ydatacolumn = 'corrected',\
       
       selectdata = True,\
       
       field = '2',\
       
       scan = '',\
       
       showgui = True)



flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'rflag',\
         
         field = '2',\
         
         scan = '',\
         
         combinescans = False,\
         
         datacolumn = 'CORRECTED',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_64


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '2',\
         
         scan = '21',\
         
         combinescans = False,\
         
         datacolumn = 'CORRECTED',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_65



flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '2',\
         
         spw = '1',\
         
         scan = '5',\
         
         combinescans = False,\
         
         datacolumn = 'CORRECTED',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_66


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '2',\
         
         spw = '10',\
         
         scan = '3,13',\
         
         antenna = 'ea11',\
         
         combinescans = False,\
         
         datacolumn = 'CORRECTED',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_68

flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '2',\
         
         spw = '1',\
         
         scan = '5',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'CORRECTED',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_69

flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '2',\
         
         spw = '8',\
         
         scan = '17,19',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'CORRECTED',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_70

flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '2',\
         
         spw = '1',\
         
         scan = '',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'CORRECTED',\
         
         action = 'apply',\
         
         display = 'data')

#flagdata_71

flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '2',\
         
         spw = '8',\
         
         scan = '20&26',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'CORRECTED',\
         
         action = 'apply',\
         
         display = 'data')


flagdata(vis = '14B-248_Hanning.MS',\
         
         mode = 'manual',\
         
         field = '2',\
         
         spw = '7',\
         
         scan = '10&20',\
         
         antenna = '',\
         
         combinescans = False,\
         
         datacolumn = 'CORRECTED',\
         
         action = 'apply',\
         
         display = 'data')


#before_applycal_9

#-----------------------------------------------------

#------------------SPLIT TARGET-----------------------


split(vis = '14B-248_Hanning.MS',\
      
      outputvis = '14B-248_Hanning-TARGET.MS',\
      
      datacolumn = 'corrected,\
      
      field ='2')


# -------------------------------------------------------------------

# -------------CLEANING TARGET---------------------------------------


os.system("rm -rf EVLA-A222_A223-dirty*  \n")

clean( vis = '14B-248_Hanning-TARGET.MS',\
      
      imagename = 'EVLA-A222_A223-dirty',\
      
      field = '2',\
      
      spw = '',\
      
      scan = '',\
      
      selectdata = True,\
      
      uvrange = '',\
      
      mode = 'mfs',\
      
      gridmode = 'widefield',\
      
      wprojplanes = 1,\
      
      niter = ,\
      
      threshold = '0.0mJy',\
      
      imagermode = 'csclean',\
      
      multiscale = [],\
      
      interactive = True,\
      
      imsize = [2048, 2048],\
      
      cell   = ['20arcsec'])




os.system("rm -rf EVLA-A222_A223*  \n")

clean( vis = '14B-248_Hanning.MS',\
      
      imagename = 'EVLA-A222_A223',\
      
      field = '2',\
      
      spw = '',\
      
      scan = '',\
      
      selectdata = True,\
      
      uvrange = '',\
      
      mode = 'mfs',\
      
      gridmode = 'widefield',\
      
      wprojplanes = 256,\
      
      niter = 10000,\
      
      threshold = '0.5mJy',\
      
      imagermode = 'csclean',\
      
      multiscale = [],\
      
      interactive = True,\
      
      imsize = [2048, 2048],\
      
      cell   = ['20arcsec'])










# -------------------------------------------------------------------

# -------COMPONENT LIST TARGET FIRST SELF-CAL------------------------


rms = float(raw_input('What is the rms? [Jy]   0.00315 '))


ia.open('A222_A223.model')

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

clearcal(vis = '14B-248_Hanning.MS',\
         
         field = '2')


ft(vis = '14B-248_Hanning.MS',\
   
   field = '2',\
   
   spw = '',\
   
   model = '',\
   
   nterms = 1,\
   
   complist = 'A222-A223_evla.cl',\
   
   incremental = False,\
   
   usescratch = True)



gaincal(vis = '14B-248_Hanning.MS',\
        
        caltable = 'G1',\
        
        field = '2',\
        
        spw = '',\
        
        scan ='',\
        
        solint = '120s',\
        
        refant = 'ea28',\
        
        gaintype = 'G',\
        
        calmode = 'p',\
        
        gaintable=[''],\
        
        gainfield = [''],\
        
        interp = [''],\
        
        append= True)




applycal(vis = '14B-248_Hanning.MS',\
         
         field = '2',\
         
         spw = '',\
         
         scan = '',\
         
         docallib = False,\
         
         gaintable=['G1'],\
         
         gainfield=['2'],\
         
         interp=['nearest'])




# -------------------------------------------------------------------

# --------FIRST CLEANING SELF-CAL TARGET-----------------------------


os.system("rm -rf A222_A223selfcal-1*  \n")

clean( vis = '14B-248_Hanning.MS',\
      
      imagename = 'A222_A223selfcal-1',\
      
      field = '2',\
      
      spw = '',\
      
      scan = '',\
      
      selectdata = True,\
      
      uvrange = '',\
      
      mode = 'mfs',\
      
      gridmode = 'widefield',\
      
      wprojplanes = 256,\
      
      niter = 10000,\
      
      threshold = '0.5mJy',\
      
      imagermode = 'csclean',\
      
      multiscale = [],\
      
      interactive = False,\
      
      mask = ['EVLA-A222_A223.mask'],\
      
      imsize = [2048, 2048],\
      
      cell   = ['20arcsec'])




# -------------------------------------------------------------------

# -------COMPONENT LIST SECOND SELF-CAL------------------------------


rms = float(raw_input('What is the rms? [Jy]    '))


ia.open('A222_A223-selfcal-test1.model')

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


clearcal(vis = '14B-248_Hanning.MS',\
         
         field = '')


ft(vis = '14B-248_Hanning.MS',\
   
   field = '2',\
   
   spw = '',\
   
   model = '',\
   
   nterms = 1,\
   
   complist = 'A222-A223_evla.cl',\
   
   incremental = False,\
   
   usescratch = True)



gaincal(vis = '14B-248_Hanning.MS',\
        
        caltable = 'G2',\
        
        field = '2',\
        
        spw = '',\
        
        scan ='',\
        
        solint = '60s',\
        
        refant = 'ea28',\
        
        gaintype = 'G',\
        
        calmode = 'p',\
        
        gaintable=[''],\
        
        gainfield = [''],\
        
        interp = [''],\
        
        append= True)





applycal(vis = '14B-248_Hanning-TARGET.MS',\
         
         field = '',\
         
         spw = '',\
         
         scan = '',\
         
         docallib = False,\
         
         gaintable=['G2'],\
         
         gainfield=[''],\
         
         interp=['nearest'])




# -------------------------------------------------------------------

# -------SECOND CLEANING SELF-CAL TARGET-----------------------------


os.system("rm -rf A222_A223-selfcal-test2*  \n")

clean( vis = '14B-248_Hanning-TARGET.MS',\
      
      imagename = 'A222_A223-selfcal-test2',\
      
      field = '',\
      
      spw = '',\
      
      scan = '',\
      
      selectdata = True,\
      
      uvrange = '',\
      
      mode = 'mfs',\
      
      gridmode = 'widefield',\
      
      wprojplanes = 256,\
      
      niter = 10000,\
      
      threshold = '0.5mJy',\
      
      imagermode = 'csclean',\
      
      multiscale = [],\
      
      interactive = False,\
      
      imsize = [2048, 2048],\
      
      cell   = ['20arcsec'])







# -------------------------------------------------------------------

# -------COMPONENT LIST THIRD SELF-CAL-------------------------------


rms = float(raw_input('What is the rms? [Jy]    '))


ia.open('A222_A223-selfcal-test2.model')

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
            
            if (pixelvalue > 20.*rms):
                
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

# -------COMPONENT LIST THIRD SELF-CAL-------------------------------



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

# -------THIRD TARGET SELF-CAL---------------------------------------


clearcal(vis = '14B-248_Hanning.MS',\
         
         field = '')


ft(vis = '14B-248_Hanning.MS',\
   
   field = '2',\
   
   spw = '',\
   
   model = '',\
   
   nterms = 1,\
   
   complist = 'A222-A223_evla.cl',\
   
   incremental = False,\
   
   usescratch = True)



gaincal(vis = '14B-248_Hanning.MS',\
        
        caltable = 'G3',\
        
        field = '2',\
        
        spw = '',\
        
        scan ='',\
        
        solint = '30s',\
        
        refant = 'ea28',\
        
        gaintype = 'G',\
        
        calmode = 'p',\
        
        gaintable=[''],\
        
        gainfield = [''],\
        
        interp = [''],\
        
        append= True)





applycal(vis = '14B-248_Hanning.MS',\
         
         field = '2',\
         
         spw = '',\
         
         scan = '',\
         
         docallib = False,\
         
         gaintable=['G3'],\
         
         gainfield=[''],\
         
         interp=['nearest'])




# -------------------------------------------------------------------

# -------THIRD CLEANING SELF-CAL TARGET------------------------------


os.system("rm -rf A222_A223-SPW5selfcal-test3*  \n")

clean( vis = '14B-248_Hanning.MS',\
      
      imagename = 'A222_A223-selfcal-test3',\
      
      field = '2',\
      
      spw = '',\
      
      scan = '',\
      
      selectdata = True,\
      
      uvrange = '',\
      
      mode = 'mfs',\
      
      gridmode = 'widefield',\
      
      wprojplanes = 256,\
      
      niter = 10000,\
      
      threshold = '0.5mJy',\
      
      imagermode = 'csclean',\
      
      
      multiscale = [],\
      
      interactive = False,\
      
      imsize = [2048, 2048],\
      
      cell   = ['20arcsec'])




