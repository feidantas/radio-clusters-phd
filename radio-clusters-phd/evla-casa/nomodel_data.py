import os,sys

Flagged=True


#-----------------------------------------------------
#------------------FLAGGING---------------------------


if not flagged:

flagdata(vis = '14B-248__spw5_nomodel.MS',\
         mode = 'rflag',\
         field = '0',\
         scan = '2',\
         combinescans = False,\
         datacolumn = 'DATA',\
         action = 'apply',\
         display = 'data')


plotms(vis = '14B-248__spw5_nomodel.MS',\
       xaxis = 'freq',\
       yaxis = 'amp',\
       selectdata = True,\
       field = '0',\
       scan = '2',\
       showgui = True)


#-----------------------------------------------------
#------------INITIAL CALIBRATION----------------------
clearcal(vis = '14B-248__spw5_nomodel.MS')

os.system("rm -rf K0 B0 G0 F0  \n")

setjy(vis = '14B-248__spw5_nomodel.MS',\
      field = '0',\
      selectdata = True,\
      scan = '2',\
      standard = 'Scaife-Heald 2012')



gaincal( vis = '14B-248__spw5_nomodel.MS',\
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

bandpass( vis = '14B-248__spw5_nomodel.MS',\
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

gaincal( vis = '14B-248__spw5_nomodel.MS',\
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

#-----------------------------------------------------
#----------SECONDARY CALIBRATION----------------------


gaincal( vis = '14B-248__spw5_nomodel.MS',\
        caltable = 'G0',\
        field = '1',\
        spw = '',\
        scan ='',\
        solint = '120s',\
        refant = 'ea22',\
        gaintype = 'G',\
        calmode = 'ap',\
        gaintable=['K0','B0','G0'],\
        gainfield = ['0','0','0'],\
        interp = ['nearest','nearest','linear'],\
        append= True)

fluxscale(vis = '14B-248__spw5_nomodel.MS',\
          caltable = 'G0',\
          fluxtable = 'F0',\
          reference = ['0'],\
          transfer = ['1'],\
          append = True,\
          antenna = '',\
          display = [])


applycal( vis = '14B-248__spw5_nomodel.MS',\
         field = '1',\
         spw = '',\
         scan = '',\
         docallib = False,\
         gaintable=['K0','B0','F0'],\
         gainfield=['0','0','1'],\
         interp=['nearest','nearest','linear'])

#-----------------------------------------------------
#------------CLEANING---------------------------------

os.system("rm -rf J0065-spw5_nomodel*  \n")
clean( vis = '14B-248__spw5_nomodel.MS',\
      imagename = 'J0065-spw5_nomodel',\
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
© 2015 Microsoft Terms Privacy & cookies Developers English (United States)
