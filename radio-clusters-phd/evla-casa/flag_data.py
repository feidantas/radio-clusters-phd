r# to run:
#  > casapy -c flag_data.py

import os,sys



flagged=True

# -------------------------------------------------------------------
# ---------------FLAGGING--------------------------------------------

if not flagged:
	# first we flag out bad spectral windows:
	flagdata(vis ='A222_2c.MS',\
		mode ='manual',\
		field ='0',\
		scan ='2',\
		spw ='1,2,11,13,14,15',\
		action ='apply',\
		display ='none')

	# We are going to plot flagdata, using all spw:
	plotms(vis = 'A222_2c.MS',\
		xaxis = 'freq',\
		yaxis = 'amp',\
		selectdata = True,\
		field = '0',\
		spw = '',\
		scan = '2',\
		avgtime = '100000',\
		coloraxis = 'spw',\
		plotfile = 'flaggin1.png',\
		showgui = False)

	# next we flag out statistical outliers:
	# no calibration applied yet: DATA column
	# 5 x standard deviation
	flagdata(vis ='A222_2c.MS',\
		mode ='rflag',\
		field ='0',\
		scan ='2',\
		spw ='',\
		datacolumn = 'DATA',\
		timedevscale = 5,\
		freqdevscale = 5,\
		action ='apply',\
		display ='none')

	plotms(vis = 'A222_2c.MS',\
		xaxis = 'freq',\
		yaxis = 'amp',\
		selectdata = True,\
		field = '0',\
		spw = '',\
		scan = '2',\
		avgtime = '100000',\
		coloraxis = 'spw',\
		plotfile = 'flaggin2.png',\
		showgui = False)

	flagdata(vis ='A222_2c.MS',\
		mode ='rflag',\
		field ='0',\
		scan ='2',\
		spw ='',\
		datacolumn = 'DATA',\
		timedevscale = 5,\
		freqdevscale = 5,\
		action ='apply',\
		display ='none')

	plotms(vis ='A222_2c.MS',\
		xaxis = 'freq',\
		yaxis = 'amp',\
		selectdata = True,\
		field = '0',\
		spw = '',\
		scan = '2',\
		avgtime = '100000',\
		coloraxis ='spw',\
		plotfile ='flaggin3.png',\
		showgui =False)

# -------------------------------------------------------------------
# -------INITIAL CALIBRATION-----------------------------------------

clearcal(vis='14B-248__3C48.MS')
os.system('rm -rf 14B-248__3C48-K0,14B-248__3C48-B0,14B-248__3C48-G0 \n')

# We set the frequency-dependent model for the calibrator
# For the correct band (<1GHz) , we chosse SH
#  setjy :: Fills the model column with the visibilities of a calibrator
setjy(vis                 = '14B-248__3C48.MS',\ #  Name of input visibility file
field               =         ''        ,\#  Field name(s)
spw                 =         ''        ,\#  Spectral window identifier (list)
selectdata          =       True        ,\#  Other data selection parameters
timerange      =         ''        ,\#  Time range to operate on (for
#   usescratch=T)
scan           =         ''        ,\#  Scan number range (for usescaratch=T)
intent         =         ''        ,\#  Observation intent
observation    =         ''        ,\#  Observation ID range (for
#   usescratch=T)

scalebychan         =       True        ,\#  scale the flux density on a per
#   channel basis or else on a per spw
#   basis
standard            = 'Scaife-Heald 2012' ,\#  Flux density standard
usescratch          =      False)        #  Will create if necessary and use the
#   MODEL_DATA







# Calibration for Phase as f(t); to correct for delay and rate as a function of time
# We choosed 'int' to calibrate each time sample individually
# The reference antenna is chosen because is closer to the centre
# the gaintype is 'G' because is a complex gain
# Calmode is 'p' for phase only calibration
#  gaincal :: Determine temporal gains from calibrator observations
gaincal(vis                 = '14B-248__3C48.MS',\#  Name of input visibility file
caltable            = '14B-248__3C48-K0' ,\#  Name of output gain calibration
#   table
field               =         ''        ,\#  Select field using field id(s) or
#   field name(s)
spw                 =         ''        ,\#  Select spectral window/channels
intent              =         ''        ,\#  Select observing intent
selectdata          =       True        ,\#  Other data selection parameters
timerange      =         ''        ,\#  Select data based on time range
uvrange        =         ''        ,\#  Select data within uvrange (default
#   units meters)
antenna        =         ''        ,\#  Select data based on antenna/baseline
scan           =         ''        ,\#  Scan number range
observation    =         ''        ,\#  Select by observation ID(s)
msselect       =         ''        ,\#  Optional complex data selection
#   (ignore for now)

solint              =      'inf'        ,\#  Solution interval: egs. 'inf', '60s'
#   (see help)
combine             =         ''        ,\#  Data axes which to combine for solve
#   (obs, scan, spw, and/or field)
preavg              =       -1.0        ,\#  Pre-averaging interval (sec) (rarely
#   needed)
refant              =     'ea22'        ,\#  Reference antenna name(s)
minblperant         =          4        ,\#  Minimum baselines _per antenna_
#   required for solve
minsnr              =        3.0        ,\#  Reject solutions below this SNR
solnorm             =      False        ,\#  Normalize average solution amplitudes
#   to 1.0 (G, T only)
gaintype            =        'K'        ,\#  Type of gain solution
#   (G,T,GSPLINE,K,KCROSS)
smodel              =         []        ,\#  Point source Stokes parameters for
#   source model.
calmode             =       'ap'        ,\#  Type of solution: ('ap', 'p', 'a')
append              =      False        ,\#  Append solutions to the (existing)
#   table
docallib            =      False        ,\#  Use callib or traditional cal apply
#   parameters
gaintable      =       ['']        ,\#  Gain calibration table(s) to apply on
#   the fly
gainfield      =       ['']        ,\#  Select a subset of calibrators from
#   gaintable(s)
interp         =       ['']        ,\#  Temporal interpolation for each
#   gaintable (=linear)
spwmap         =         []        ,\#  Spectral windows combinations to form
#   for gaintables(s)

parang              =      False)        #  Apply parallactic angle correction on
#   the fly




# Bandpass calibration corrects for the response of the receiver as a function of frequency.
# solving for frequency-dependent model, f(\nu)
# the solint is choosen 'inf' to solve for all samples in scan as a single time
# We choose 'G0' for correcting the calibration of 'phase' among the antennas
#  bandpass :: Calculates a bandpass calibration solution
bandpass(vis                 = '14B-248__3C48.MS' ,\#  Name of input visibility file
caltable            = '14B-248__3C48-B0' ,\#  Name of output gain calibration
#   table
field               =         ''        ,\#  Select field using field id(s) or
#   field name(s)
spw                 =         ''        ,\#  Select spectral window/channels
intent              =         ''        ,\#  Select observing intent
selectdata          =       True        ,\#  Other data selection parameters
timerange      =         ''        ,\#  Select data based on time range
uvrange        =         ''        ,\#  Select data within uvrange (default
#   units meters)
antenna        =         ''        ,\#  Select data based on antenna/baseline
scan           =         ''        ,\#  Scan number range
observation    =         ''        ,\#  Select by observation ID(s)
msselect       =         ''        ,\#  Optional complex data selection
#   (ignore for now)

solint              =      'inf'        ,\#  Solution interval in time[,freq]
combine             =         ''        ,\#  Data axes which to combine for solve
#   (obs, scan, spw, and/or field)
refant              =     'ea22'        ,\#  Reference antenna name(s)
minblperant         =          3        ,\  Minimum baselines _per antenna_
#   required for solve
minsnr              =        3.0        ,\  Reject solutions below this SNR (only
#   applies for bandtype = B)
solnorm             =      False        ,\#  Normalize average solution amplitudes
#   to 1.0
bandtype            =        'B'        ,\#  Type of bandpass solution (B or
#   BPOLY)
fillgaps       =          0        ,\#  Fill flagged solution channels by
#   interpolation

smodel              =         []        ,\#  Point source Stokes parameters for
#   source model.
append              =      False        ,\#  Append solutions to the (existing)
#   table
docallib            =      False        ,\#  Use callib or traditional cal apply
#   parameters
gaintable      = ['14B-248__3C48-K0'] ,\#  Gain calibration table(s) to apply
#   on the fly
 gainfield      =       ['']        ,\#  Select a subset of calibrators from
#   gaintable(s)
interp         = ['nearest']       ,\#  Interpolation mode (in time) to use
#   for each gaintable
spwmap         =         []        ,\#  Spectral windows combinations to form
#   for gaintables(s)

parang              =      False)        #  Apply parallactic angle correction





# Calibration for Phase as f(t)
# We choosed 'int' to calibrate each time sample individually
# The reference antenna is chosen because is closer to the centre
# the gaintype is 'G' because is a complex gain
# Calmode is 'p' for phase only calibration
#  gaincal :: Determine temporal gains from calibrator observations
gaincal(vis                 = '14B-248__3C48.MS' ,\#  Name of input visibility file
caltable            = '14B-248__3C48-G0' ,\#  Name of output gain calibration
#   table
field               =         ''        ,\#  Select field using field id(s) or
#   field name(s)
spw                 =         ''        ,\#  Select spectral window/channels
intent              =         ''        ,\#  Select observing intent
selectdata          =       True        ,\#  Other data selection parameters
timerange      =         ''        ,\#  Select data based on time range
uvrange        =         ''        ,\#  Select data within uvrange (default
#   units meters)
antenna        =         ''        ,\#  Select data based on antenna/baseline
scan           =         ''        ,\#  Scan number range
observation    =         ''        ,\#  Select by observation ID(s)
msselect       =         ''        ,\#  Optional complex data selection
#   (ignore for now)

solint              =      'int'        ,\#  Solution interval: egs. 'inf', '60s'
#   (see help)
combine             =         ''        ,\#  Data axes which to combine for solve
#   (obs, scan, spw, and/or field)
preavg              =       -1.0        ,\#  Pre-averaging interval (sec) (rarely
#   needed)
refant              =     'ea22'        ,\#  Reference antenna name(s)
minblperant         =          4        ,\#  Minimum baselines _per antenna_
#   required for solve
minsnr              =        3.0        ,\#  Reject solutions below this SNR
solnorm             =      False        ,\#  Normalize average solution amplitudes
#   to 1.0 (G, T only)
gaintype            =        'G'        ,\#  Type of gain solution
#   (G,T,GSPLINE,K,KCROSS)
smodel              =         []        ,\#  Point source Stokes parameters for
#   source model.
calmode             =       'ap'        ,\#  Type of solution: ('ap', 'p', 'a')
append              =      False        ,\#  Append solutions to the (existing)
#   table
docallib            =      False        ,\#  Use callib or traditional cal apply
#   parameters
gaintable      = ['14B-248__3C48-K0', '14B-248__3C48-B0'] ,\#  Gain
#   calibration table(s) to apply on the
#   fly
gainfield      =       ['']        ,\#  Select a subset of calibrators from
#   gaintable(s)
interp         = ['nearest', 'nearest'] ,\#  Temporal interpolation for each
#   gaintable (=linear)
spwmap         =         []        ,\#  Spectral windows combinations to form
#   for gaintables(s)

parang              =      False)        #  Apply parallactic angle correction on
#   the fly





# We apply the both calibration to correct the data
         #  applycal :: Apply calibrations solutions(s) to data
         vis                 = '14B-248__3C48.MS' #  Name of input visibility file
         field               =        '0'        #  Select field using field id(s) or
         #   field name(s)
         spw                 =         ''        #  Select spectral window/channels
         intent              =         ''        #  Select observing intent
         selectdata          =       True        #  Other data selection parameters
         timerange      =         ''        #  Select data based on time range
         uvrange        =         ''        #  Select data within uvrange (default
         #   units meters)
         antenna        =         ''        #  Select data based on antenna/baseline
         scan           =        '2'        #  Scan number range
         observation    =         ''        #  Select by observation ID(s)
         msselect       =         ''        #  Optional complex data selection
         #   (ignore for now)
         
         docallib            =      False        #  Use callib or traditional cal apply
         #   parameters
         gaintable      = ['14B-248__3C48-K0', '14B-248__3C48-B0', '14B-248__3C48-G0'] #  G
         #   ain calibration table(s) to apply on
         #   the fly
         gainfield      =       ['']        #  Select a subset of calibrators from
         #   gaintable(s)
         interp         = ['nearest', 'nearest', 'linear'] #  Interp type in
         #   time[,freq], per gaintable.
         #   default==linear,linear
         spwmap         =         []        #  Spectral windows combinations to form
         #   for gaintables(s)
         calwt          =     [True]        #  Calibrate data weights per gaintable.
         
         parang              =       True        #  Apply parallactic angle correction
         applymode           =         ''        #  Calibration mode: ""="calflag","calfl
         #   agstrict","trial","flagonly","flagon
         #   lystrict", or "calonly"
         flagbackup          =       True        #  Automatically back up the state of
         #   flags before the run?


plotms(vis = '14B-248__3C48.MS',\
	xaxis = 'freq',\
	yaxis = 'amp',\
	selectdata = True,\
	field = '0',\
	spw = '',\
	scan = '2',\
	ydatacolumn = 'corrected',\
	avgtime = '100000',\
	coloraxis = 'spw',\
	plotfile ='calib1.png',\
	showgui = False)




# -------------------------------------------------------------------
# -------INITIAL CLEANING--------------------------------------------

         vis                 = '14B-248__3C48.MS' #  Name of input visibility file
         imagename           = '14B-248__3C48-Test3' #  Pre-name of output images
         outlierfile         =         ''        #  Text file with image names, sizes,
         #   centers for outliers
         field               =         ''        #  Field Name or id
         spw                 =         ''        #  Spectral windows e.g. '0~3', '' is
         #   all
         selectdata          =       True        #  Other data selection parameters
         timerange      =         ''        #  Range of time to select from data
         uvrange        =         ''        #  Select data within uvrange
         antenna        =         ''        #  Select data based on antenna/baseline
         scan           =         ''        #  Scan number range
         observation    =         ''        #  Observation ID range
         intent         =         ''        #  Scan Intent(s)
         
         mode                =      'mfs'        #  Spectral gridding type (mfs, channel,
         #   velocity, frequency)
         nterms         =          1        #  Number of Taylor coefficients to
         #   model the sky frequency dependence
         reffreq        =         ''        #  Reference frequency (nterms > 1),''
         #   uses central data-frequency
         
         gridmode            = 'widefield'       #  Gridding kernel for FFT-based
         #   transforms, default='' None
         wprojplanes    =        124        #  Number of w-projection planes for
         #   convolution
         facets         =          1        #  Number of facets along each axis
         #   (main image only)
         
         niter               =        500        #  Maximum number of iterations
         gain                =        0.1        #  Loop gain for cleaning
         threshold           = '2.0mJy/beam'     #  Flux level to stop cleaning, must
         #   include units: '1.0mJy'
         psfmode             =    'clark'        #  Method of PSF calculation to use
         #   during minor cycles
         imagermode          =  'csclean'        #  Options: 'csclean' or 'mosaic', '',
         #   uses psfmode
         cyclefactor    =        1.5        #  Controls how often major cycles are
         #   done. (e.g. 5 for frequently)
         cyclespeedup   =         -1        #  Cycle threshold doubles in this
         #   number of iterations
         
         multiscale          =         []        #  Deconvolution scales (pixels); [] =
         #   standard clean
         interactive         =       True        #  Use interactive clean (with GUI
         #   viewer)
         npercycle      =        100        #  Clean iterations before interactive
         #   prompt (can be changed)
         
         mask                =         []        #  Cleanbox(es), mask image(s),
         #   region(s), or a level
         imsize              =        512        #  x and y image size in pixels.  Single
         #   value: same for both
         cell                = '4.5arcsec'       #  x and y cell size(s). Default unit
         #   arcsec.
         phasecenter         =         ''        #  Image center: direction or field
         #   index
         restfreq            =         ''        #  Rest frequency to assign to image
         #   (see help)
         stokes              =        'I'        #  Stokes params to image (eg
         #   I,IV,IQ,IQUV)
         weighting           =  'natural'        #  Weighting of uv (natural, uniform,
         #   briggs, ...)
         uvtaper             =      False        #  Apply additional uv tapering of
         #   visibilities
         modelimage          =         ''        #  Name of model image(s) to initialize
         #   cleaning
         restoringbeam       =       ['']        #  Output Gaussian restoring beam for
         #   CLEAN image
         pbcor               =      False        #  Output primary beam-corrected image
         minpb               =        0.2        #  Minimum PB level to use
         usescratch          =      False        #  True if to save model visibilities in
         #   MODEL_DATA column
         allowchunk          =      False        #  Divide large image cubes into channel
         #   chunks for deconvolution


# Self-Calibration for primary

gaincal( vis = 'A222_2c.MS',\
	caltable = 'G0-P',\
	field = '0',\
	spw = '',\
	scan ='',\
	solint = 'int',\
	refant = 'ea22',\
	gaintype = 'G',\
	calmode = 'ap',/
	gaintable=['K0','B0','G0'],/
	gainfield = ['nearest','nearest','linear'],\
	interp = ['0','0','0'],\
	append=True)

# Secondary Calibration for primary
# We apply the both calibration to correct the data
applycal( vis = 'A222_2c.MS',\
	field = '0',\
	spw = '',\
	scan = '',\
	docallib = False,\
	gaintable = ['K0','B0','G0-P'])

# -------------------------------------------------------------------
# -------SECONDARY CLEANING------------------------------------------

clean( vis = 'A222_2c.MS',\
	imagename = '',\
	field = '1',\
	spw = '',\
	scan = '2',\
	mode = 'mfs',\
	gridmode = 'widefield',\
	wprojplanes = 124,\
	imagemode = 'csclean',\
	interactive = True,\)




# First Calibration for secondary
# We apply the both calibration to correct the data
applycal( vis = 'A222_2c.MS',\
	field = '1',\
	spw = '',\
	scan = '',\
	docallib = False,\
	gaintable = ['K0','B0','G0-P'])

# -------------------------------------------------------------------
# -------FIRST CLEANING SECONDARY------------------------------------

clean( vis = 'A222_2c.MS',\
	imagename = '',\
	field = '1',\
	spw = '',\
	scan = '',\
	mode = 'mfs',\
	gridmode = 'widefield',\
	wprojplanes = 124,\
	imagermode = 'csclean',\
	interactive = True)


# Self-calibration for secondary

gaincal( vis = 'A222_2c.MS',\
	caltable = 'G1',\
	field = '1',\
	spw = '',\
	scan ='',\
	solint = 'int',\
	refant = 'ea22',\
	gaintype = 'G',\
	calmode = 'ap',/
	gaintable=['K0','B0','G0','G0-P'],/
	gainfield = ['nearest','nearest','linear','linear'],\
	interp = ['0','0','0','1'],\
	append=True)

# -------------------------------------------------------------------
# -------MODEL CALIBRATION-------------------------------------------

# Calibration for Phase as f(t)
# We choosed 'int' to calibrate each time sample individually
# The reference antenna is chosen because is closer to the centre
# the gaintype is 'G' because is a complex gain
# Calmode is 'p' for phase only calibration
gaincal( vis = 'A222_2c.MS',\
        caltable = 'G-MODEL',\
        field = '0',\
        spw = '',\
        scan ='2',\
        solint = 'int',\
        refant = 'ea22',\
        gaintype = 'G',\
        calmode = 'p',/
        gaintable=['K0','B0'])

# -------------------------------------------------------------------
# -------SECONDARY CLEANING------------------------------------------

clean( vis = 'A222_2c.MS',\
	imagename = '',\
	field = '1',\
	spw = '',\
	scan = '',\
	mode = 'mfs',\
	gridmode = 'widefield',\
	wprojplanes = 124,\
	imagermode = 'csclean',\
	interactive = True)

# First Calibration for target
# We apply the both calibration to correct the data
applycal( vis = 'A222_2c.MS',\
	field = '2',\
	spw = '',\
	scan = '',\
	docallib = False,\
	gaintable = ['K0','B0','G0-P','G1'])

# -------------------------------------------------------------------
# -------FIRST CLEANING TARGET---------------------------------------

clean( vis = 'A222_2c.MS',\
	imagename = '',\
	field = '2',\
	spw = '',\
	scan = '',\
	mode = 'mfs',\
	gridmode = 'widefield',\
	wprojplanes = 124,\
	imagermode = 'csclean',\
	interactive = True,\
    imsize = [256, 256],\
    cell   = ['1.0arcsec'])
# Self-calibration for secondary

gaincal( vis = 'A222_2c.MS',\
	caltable = 'G2',\
	field = '2',\
	spw = '',\
	scan ='',\
	solint = 'int',\
	refant = 'ea22',\
	gaintype = 'G',\
	calmode = 'ap',/
	gaintable=['K0','B0','G0','G0-P','G1'],/
	gainfield = ['nearest','nearest','linear','linear','linear'],\
	interp = ['0','0','0','1','2'],\
	append=True)

# -------------------------------------------------------------------
# -------SECONDARY CLEANING------------------------------------------

clean( vis = 'A222_2c.MS',\
	imagename = '',\
	field = '1',\
	spw = '',\
	scan = '',\
	mode = 'mfs',\
	gridmode = 'widefield',\
	wprojplanes = 124,\
	imagermode = 'csclean',\
	interactive = True)


# -------------------------------------------------------------------
# -------MODEL DATA CONTAMINATION------------------------------------


import os,sys

#use the ft() task in casapy to transform 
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
direction='J2000 12h00m46.54s -34d10m00.0s'
cl.addcomponent(dir=direction, flux=1.0, fluxunit='Jy', freq='1.4GHz',shape='point', spectrumtype = 'constant')

# write a component list file:
cl.rename('J0006_nvss.cl')
 
# close everything down:
cl.done()
# ------------------------------------------------------------------

