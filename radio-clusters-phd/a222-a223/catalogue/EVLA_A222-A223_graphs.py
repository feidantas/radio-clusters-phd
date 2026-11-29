#!/usr/bin/env python

import sys
import numpy as np
import pylab as pl
import heapq
import math as m
import pyfits
from scipy import integrate
from scipy.stats import poisson, norm
from scipy.optimize import curve_fit
from scipy.misc import factorial
from astropy import units as u
from astropy.coordinates import SkyCoord
from astropy.coordinates import SkyOffsetFrame, ICRS
from astropy.coordinates import match_coordinates_sky
from astropy.table import Table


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



####################################################################################################

        c= 3*10**(8)
        freq = 3.68*10**(8)
        PB_FWHM = 1.22*(c/(freq))/25 # in radians
        
        print "PB_EVLA (in radians)",PB_FWHM
        
        
        A_FWHM = np.pi*((PB_FWHM/2)**2)
        
    
        
        #print A_FWHM
        
        r = np.arange(0,PB_FWHM/2,0.001)
        
        
        # in steradians:
        
        
        
        std_r = np.std(r)
        
        print "EVLA radius", r
        print "EVLA standard dev radius", std_r


        

        frac_A = (r)**2/(PB_FWHM/2)**2


        print "Fraction area:", frac_A


        # We can then plot these data using the pylab library:
        pl.subplot(111)
        pl.xlabel("Radius [rad]",fontsize=12)
        pl.ylabel("frac_A [steradians]",fontsize=12)
        pl.scatter(r ,frac_A,c='r',marker='o')
        pl.title("Fraction Area x radius",fontsize=20)
        #pl.xscale('log')
        pl.show()
        



        G = (PB_FWHM)/(np.sqrt(2*np.log(2)))

        PB_val = np.exp(-(r)**2/(2*(G)**2))



        # We can then plot these data using the pylab library:
        pl.subplot(111)
        pl.xlabel("Radius [rad]",fontsize=12)
        pl.ylabel("PB_val [rad]",fontsize=12)
        pl.scatter(r ,PB_val,c='r',marker='o')
        pl.title("PB values x radius",fontsize=20)
        #pl.xscale('log')
        pl.show()
        
        G_rms = 0.6340


        S_det = 5 * G_rms

        S_obs = S_det/PB_val
        
        print len(S_obs)
        



        # We can then plot these data using the pylab library:
        pl.subplot(111)
        pl.xlabel("S_obs [Jy]",fontsize=12)
        pl.ylabel("frac_A [steradians]",fontsize=12)
        pl.scatter(S_obs ,frac_A,c='r',marker='o')
        pl.plot(S_obs, frac_A, c='black', linestyle='--')
        pl.title("Fraction Area x Observed Flux Density",fontsize=20)
        pl.xscale('log')
        pl.show()




####################################################################################################


 

        # Load NVSS tables:
        data2 = np.loadtxt(infile2, delimiter=None, dtype=np.float, usecols = (0,1,2,10,11,12,13))



        # Table is converted in degrees
        rad = data2[:,0] #radius (degrees)
        ra2 = data2[:,1] #degrees
        dec2 = data2[:,2] #degrees
        ra2_err = data2[:,3] # (s)
        dec2_err = data2[:,4] # arcsec
        S_NVSS = data2[:,5]
        S_NVSSerr = data2[:,6]        #print DEC2err

        # Fit a normal distribution to the data:
        mu, std = norm.fit(rad)
    
    
    
    
        # Plot the histogram.
        pl.hist(rad, bins=30, range=[-1, 8], normed=True, alpha=0.6, lw=1, color='white')
        
        
        
        # Plot the PDF.
        xmin, xmax = pl.xlim()
        x = np.linspace(xmin, xmax, 30)
        p = norm.pdf(x, mu, std)
        pl.plot(x, p, 'k', color = 'red',linewidth=2)
        title = "NVSS  A222-A223 Fit results: mu = %.2f,  std = %.2f" % (mu, std)
        pl.title(title)
        pl.xlabel("Radius [degrees]",fontsize=20)
        pl.xticks(fontsize=15)
        pl.ylabel("$N_{sources}$",fontsize=20)
        pl.yticks(fontsize=15)
        pl.show()

        # get poisson deviated random numbers
        data1 = np.random.poisson(2, 1000)
        data2 = np.random.poisson(2, 1000)


        # the bins should be of integer width, because poisson is an integer distribution
        entries1, bin_edges1, patches1 = pl.hist(ST*1000, bins=30, range=[0, 50], normed=True,histtype='stepfilled', alpha=0.6, color = 'grey')
        entries2, bin_edges2, patches2 = pl.hist( S_NVSS, bins=30, range=[0, 50], normed=True, alpha=0.6, color = 'white')
        #print entries1
        
        # calculate binmiddles
        bin_middles1 = 0.5*(bin_edges1[1:] + bin_edges1[:-1])
        bin_middles2 = 0.5*(bin_edges2[1:] + bin_edges2[:-1])
        
        
        # poisson function, parameter lamb is the fit parameter
        def poisson(k, lamb):
            return (lamb**k/factorial(k)) * np.exp(-lamb)
        
        #fit with curve_fit
        p1, cov_matrix = curve_fit(poisson, bin_middles1, entries1)
        p1, cov_matrix = curve_fit(poisson, bin_middles2, entries2)
        
        #errors
        
        #menStd= np.sqrt(y)
        #width=0.05
        #pl.bar(bin_middles1,q,width=width, color='b', xerr=menStd)
        #pl.bar(bin_middles2,r,width=width, color='b', xerr=menStd)
        
        # plot poisson-deviation with fitted parameter
        ax=pl.subplot(111)
        pl.hist(ST*1000, bins=30, range=[0, 50],histtype='stepfilled',alpha=0.6, normed=True, facecolor='grey', lw=1, label='EVLA')
        pl.hist(S_NVSS, bins=30, range=[0, 50],histtype='bar',alpha=0.6, normed=True, facecolor='white', lw=1, label ='NVSS')
        x_plot = np.linspace(0, 20, 1000)
        #pl.title("A222/A223 Fitted",fontsize=20)
        pl.xlabel("S [mJy]",fontsize=20)
        pl.xticks(fontsize=15)
        pl.ylabel("$N_{sources}$",fontsize=20)
        pl.yticks(fontsize=15)
        pl.legend(loc = 'upper right')
        pl.plot(x_plot, poisson(x_plot, *p1), 'r-', lw=2)
        pl.show()



####################################################################################################




####################################################################################################

        # Target position (degrees) - This is the point of reference given by EVLA observations
        ra0 = 24.4167 #ra 01:37:40.00
        dec0 = -12.8833 #dec -12.53.00.00
        
        #Perform variations on the RA DEC positions (degrees)
        Pr1= (ra1 - ra0)# variation RA
        Pd1= (dec1-dec0)# variation DEC
        Pr2= (ra2 - ra0)# variation RA
        Pd2= (dec2-dec0)# variation DEC
        #print Pr1
        #print Pd1


        # Filament = 14 arcmin - sc = 1.42 kpc/arcsec - sc = 85.71 Kpc/arcmin - 1.2 Mpc
        # Cluster Diamatre;
        # A222 = 18 arcmin - sc = 4244 pc/arcsec =  4.244 kpc/arcsec = 254.67 kpc/arcmin =  15.28 Mpc/degree - 4.57 Mpc
        # A223 = 20 arcmin - sc = 4125 pc/arcsec =  4.125 kpc/arcsec = 247.50 kpc/arcmin =  14.85 Mpc/degree - 4.93 Mpc



        
        
####################################################################################################
        # DEFINE OFFSET STUFF:

        # OFFSET RA and DEC of sources in EVLA an NVSS catalogue.
        
        c = SkyCoord(ra=ra1*u.degree, dec=dec1*u.degree)#EVLA
        catalog = SkyCoord(ra=ra2*u.degree, dec=dec2*u.degree)#NVSS
        idx, d2d, d3d = c.match_to_catalog_sky(catalog)
        

        #print idx
        
        matches = catalog[idx]
        
    
        
        ra_match = (matches.ra).deg
        dec_match = (matches.dec).deg
        
        
        
        print "Number os sources matched:", len(ra_match), len(dec_match)
        

        #print"RA matches:", ra_match
        #print "DEC matches:", dec_match
        
        dra = ra_match - ra0
        ddec = dec_match - dec0
        
        #print dra, ddec
        
        # define the size of the PSF:
        EVLA_PSF = 0.000365016221 # in radians [75.29 arcsec]


        # select clusters within r_200
        #mask=np.where(d2d[:,]<=0.00035)[0] #
        #member_r=r[mask,]
        #member_r=d2d[mask,]
        #cluster_gal=all_galaxies[mask,:]
        #print mask


        

####################################################################################################
        # EVLA and NVSS need to be in J2000 for offsetting:
        # Compute hours, min, sec from an angle in degrees.


        ra1_J2000 = c.ra
   
        dec1_J2000 = c.dec
        
    
        
        ra2_J2000 = matches.ra
        dec2_J2000 = matches.dec
        
        #print ra1_J2000.shape, ra2_J2000.shape
        
        mm1 = SkyCoord(ra1_J2000, dec1_J2000)# EVLA - src 477
        mm2 = SkyCoord(ra2_J2000, dec2_J2000)# NVSS
        
        
        ra_offset = (mm2.ra - mm1.ra) * np.cos(mm1.dec.to('radian'))
        #print np.cos(mm1.dec.to('radian'))
        
        dec_offset = (mm2.dec - mm1.dec).to('deg')
       


        k_ra = ra_offset[np.where(np.sqrt(ra_offset.value**2+dec_offset.value**2)<0.01)]*3600
        
        
        
        k_dec = dec_offset[np.where(np.sqrt(ra_offset.value**2+dec_offset.value**2)<0.01)]*3600
        
        
        #print "EVLA to NVSS RA and DEC OFFSET:", (k_ra, k_dec)

        ra_offset_std = np.std(k_ra)
        dec_offset_std = np.std(k_dec)
        #print "ra and dec offset standard deviation:", ra_offset_std, dec_offset_std


        std_pos = np.array(np.sqrt((ra_offset_std)**2 + (dec_offset_std)**2))

        print "RA & DEC OFFSET standard deviation:", std_pos

        ra_offset_mean =np.array(np.mean(k_ra))

        dec_offset_mean =  np.array(np.mean(k_dec))

        print "RA & DEC OFFSET mean values:", ra_offset_mean, dec_offset_mean
        
        
        #RA & DEC only for matched sources

        fig=pl.figure()
        ax=fig.add_subplot(111)
        ax.set_xlabel("RA [arcsec]")
        ax.set_ylabel("Dec [arcsec]")
        pl.scatter(k_ra, k_dec, c='r',marker='o', alpha=1.0 )
        #ax.set_title("A222-A223 Radio Sources",fontsize=20)
        #\Delta RA , \Delta Dec Lines
        pl.axhline(y= dec_offset_mean, color='black', linestyle= '--', zorder=1)
        pl.axvline(x= ra_offset_mean,  color='black', linestyle= '--', zorder=1)
        #pl.legend(loc = 'upper right')
        # set axes range
        pl.gca().set_aspect('equal', adjustable='box')
        # Plot standard deviation contours
        circ1 = pl.Circle((ra_offset_mean, dec_offset_mean), radius=std_pos, color='black', fill = False, alpha=1.0, linewidth=2)
        circ2 = pl.Circle((ra_offset_mean, dec_offset_mean), radius=2*std_pos, color='black', fill = False, alpha=1.0, linewidth=2)
        circ3 = pl.Circle((ra_offset_mean, dec_offset_mean), radius=3*std_pos, color='black', fill = False, alpha=1.0, linewidth=2)
        def_lim=1.0
        pl.xlim([-30.*def_lim,30*def_lim+ra_offset_mean])
        pl.ylim([-30.*def_lim,30*def_lim+dec_offset_mean])
        ax.add_patch(circ1)
        ax.add_patch(circ2)
        ax.add_patch(circ3)
        pl.show()
        



        '''
        # Extracting only data for 2-Dimensions RA DEC:
        
        
        
        fig=pl.figure()
        ax=fig.add_subplot(111)
        ax.set_xlabel("RA [Degrees]")
        ax.set_ylabel("Dec [Degrees]")
        ax.scatter(ra_offset, dec_offset, c='g',marker='o', alpha=1.0 )
        ax.scatter(Pr1,Pd1,c='r',marker='o', alpha=1.0, label = 'EVLA')
        ax.scatter(dra,ddec,c='b',marker='o', alpha=1.0, label = 'NVSS')
        #ax.set_title("A222-A223 Radio Sources",fontsize=20)
        #\Delta RA , \Delta Dec Lines
        pl.axhline(y= dec_offset_mean, color='black', linestyle= '--', zorder=1)
        pl.axvline(x= ra_offset_mean,  color='black', linestyle= '--', zorder=1)
        pl.legend(loc = 'upper right')
        pl.gca().set_aspect('equal', adjustable='box')
        # set axes range
        pl.xlim(-6, 6)
        pl.ylim(-6, 6)
        # Plot standard deviation contours
        circ1 = pl.Circle((0, 0), radius=std, color='black', fill = False, alpha=1.0, linewidth=2)
        circ2 = pl.Circle((0, 0), radius=2*std, color='black', fill = False, alpha=1.0, linewidth=2)
        circ3 = pl.Circle((0, 0), radius=3*std, color='black', fill = False, alpha=1.0, linewidth=2)
        ax.add_patch(circ1)
        ax.add_patch(circ2)
        ax.add_patch(circ3)
        pl.show()
        '''


if __name__ == "__main__":
    fit_coord()











