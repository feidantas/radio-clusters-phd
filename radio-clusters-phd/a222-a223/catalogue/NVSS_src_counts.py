 #!/usr/bin/env python

import sys
import numpy as np
import pylab as pl
from scipy import integrate
from scipy.stats import poisson, norm
from scipy.optimize import curve_fit
from scipy.misc import factorial
from astropy import units as u
from astropy.coordinates import SkyCoord
from astropy.coordinates import SkyOffsetFrame, ICRS
from astropy.coordinates import match_coordinates_sky


# define a function:
def fit_coord():
    
        # The input file should have 15 columns:

        infile1="A222-A223_catlog_ascii.txt"
        infile2="A222-A223_NVSS.txt"
        
        
        # We will use a standard routine called "loadtxt" from the numpy library:
        # RA, E_RA, DEC, E_DEC, Total_Flux, E_Total_flux
        
        data1 = np.loadtxt(infile1, delimiter=None, dtype=np.float, usecols = (2,3,4,5,6,7,8,9,38,39,40,41,42,43))

        #print data1

        # We can extract each of the different columns:
        
        ra1 = data1[:,0] #degrees
        ra1_err = data1[:,1] #degrees
        dec1 = data1[:,2] #degrees
        dec1_err = data1[:,3] #degrees
        ST = data1[:,4] #Total_Flux
        ST_e = data1[:,5] #E_Total_Flux real
        S_peak = data1[:,6] # Peak_Flux measured
        E_peak = data1[:,7] # Peak_Flux_error
        Isl_Total_flux = data1[:,8]
        E_Isl_Total_flux = data1[:,9]
        rms = data1[:,10] # Isl_rms
        rms_mean = data1[:,11] #Isl_mean
        Resid_Isl_rms = data1[:,12]
        Resid_Isl_mean = data1[:,13]
        #print ra1, dec1




 

        # Load NVSS tables:
        data2 = np.loadtxt(infile2, delimiter=None, dtype=np.float, usecols = (0,1,2,10,11,12,13))



        # Table is converted in degrees
        rad = data2[:,0] #radius (degrees)
        ra2 = data2[:,1] #degrees
        dec2 = data2[:,2] #degrees
        ra2_err = data2[:,3] # (s)
        dec2_err = data2[:,4] # arcsec
        S_NVSS = data2[:,5]
        S_NVSSerr = data2[:,6]#print DEC2err
        #majsize = data2[:,7]
        #minsize = data2[:,8]
        
        
        #print majsize
        #print minsize
        
        
        # The NVSS beam is a circular gaussian of width 45 arcseconds, so the width in degrees is 45/3600 (3600 arcseconds in a degree).
        NVSS_BEAM = 45/3600


        # To calculate the total flux density we just need to multiply the peak flux density by the area of the source.
        # The beam of the NVSS (which we defined at the beginning of this tutorial) is also an elliptical Gaussian. We therefore just need to multiply the peak flux densities by the areas in units of the NVSS beam. This should be: totalflux=peakflux x (majsize x minsize) / (NVSSBEAM x NVSSBEAM)
        
        #totalflux_NVSS = S_NVSS*(majsize*minsize)/(NVSS_BEAM)**2






        # EVLA source counts:

        num_src_evla = 858
        minflux = np.min(ST)
        maxflux = np.max(ST)



        #print minflux
        #print maxflux



        # Set up a list of 50 logarithically spaced bins from 'minflux' to 10 Jy (logspace takes log10(range) as input)
        bin = np.logspace(np.log10(minflux),1.0,50)

        widths = bin[1:]-bin[:-1] #  The linear widths of the bins (ie. bins[i+1]-bins[i])
        centres = 0.5*(bin[1:] + bin[:-1]) #  The centres of the bins (ie. (bins[i] + bins[i+1])/2)
        counts = 30       #  The number of NVSS catalogue sources in each bin (np.histogram should be useful here- look it up online)        #


        #Set up a log-log plot for N as a function of S
        figure=pl.figure(figsize=(15,10))
        pl.ylabel("N")
        pl.xlabel("S (Jy)")
        pl.yscale('log')
        pl.xscale('log')



        #Calculate n(s)

        n=(counts)/((widths)*ST)

        print n

        '''

        # Set up a log-log plot for n(s) as a function of S
        figure=pl.figure(figsize=(15,10))
        pl.ylabel("n(s)")
        pl.xlabel("S (Jy)")
        pl.yscale('log')
        pl.xscale('log')


        #Calculate the normalised Euclidean count




        #Set up Figure for plotting
        figure=pl.figure(figsize=(15,10))
        pl.ylabel("n(s) / S^-2.5")
        pl.xlabel("S (Jy)")
        pl.yscale('log')
        pl.xscale('log')

        '''




if __name__ == "__main__":
    fit_coord()











